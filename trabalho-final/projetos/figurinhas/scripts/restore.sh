#!/usr/bin/env bash
# =============================================================================
#  Restore COMPLETO do Álbum de Figurinhas a partir de um arquivo gerado pelo backup.sh
#
#  Uso:  ./scripts/restore.sh backups/backup_figurinhas_2026-12-01_0300.tar.gz
#        ./scripts/restore.sh backup_figurinhas_2026-12-01_0300.tar.gz   (baixa do Drive se não achar)
#        ./scripts/restore.sh <arquivo> --sim                           (não pede confirmação)
#
#  O que ele faz:
#    1. abre o pacote do backup
#    2. recupera o .env, se ele não existir (máquina nova / pasta apagada)
#    3. sobe o banco, APAGA o banco atual e carrega o banco.sql
#    4. APAGA as imagens atuais e devolve as do backup
#    5. sobe a aplicação de novo
# =============================================================================
set -euo pipefail
export PATH="/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin"

log() { echo "[$(date '+%Y-%m-%d %H:%M:%S')] $*"; }
trap 'log "ERRO na linha $LINENO: restore interrompido"' ERR

if [ $# -lt 1 ]; then
  echo "Uso: $0 <arquivo-de-backup.tar.gz> [--sim]"
  exit 1
fi

ARG="$1"
CONFIRMAR="${2:-}"
PASTA_PROJETO="$(cd "$(dirname "$0")/.." && pwd)"
PROJETO="figurinhas"

# Caminho absoluto do arquivo (antes de mudar de pasta)
if [ -f "$ARG" ]; then
  ARQUIVO="$(cd "$(dirname "$ARG")" && pwd)/$(basename "$ARG")"
elif [ -f "$PASTA_PROJETO/backups/$(basename "$ARG")" ]; then
  ARQUIVO="$PASTA_PROJETO/backups/$(basename "$ARG")"
else
  ARQUIVO=""
fi

cd "$PASTA_PROJETO"
mkdir -p backups logs
[ -f .env ] && { set -a; . ./.env; set +a; }

# Não achou o arquivo aqui? Tenta baixar do Google Drive.
if [ -z "$ARQUIVO" ]; then
  if command -v rclone >/dev/null && [ -n "${RCLONE_DESTINO:-}" ]; then
    log "Arquivo não está no computador. Baixando de $RCLONE_DESTINO..."
    mkdir -p backups
    rclone copy "$RCLONE_DESTINO/$(basename "$ARG")" backups/
    ARQUIVO="$PASTA_PROJETO/backups/$(basename "$ARG")"
    [ -f "$ARQUIVO" ] || { log "ERRO: não encontrei $(basename "$ARG") no Drive"; exit 1; }
  else
    log "ERRO: arquivo $ARG não encontrado"
    exit 1
  fi
fi

if [ "$CONFIRMAR" != "--sim" ]; then
  echo "ATENÇÃO: os dados ATUAIS do $PROJETO (banco e imagens) serão SUBSTITUÍDOS por:"
  echo "         $(basename "$ARQUIVO")"
  read -r -p "Digite SIM para continuar: " resposta
  [ "$resposta" = "SIM" ] || { echo "Cancelado."; exit 0; }
fi

TMP="$(mktemp -d)"
trap 'rm -rf "$TMP"' EXIT

log "==== Restore de $PROJETO iniciado ===="
log "1/5 Abrindo o pacote $(basename "$ARQUIVO")..."
tar xzf "$ARQUIVO" -C "$TMP"
PACOTE="$(find "$TMP" -mindepth 1 -maxdepth 1 -type d -name 'backup_*' | head -n 1)"
for parte in banco.sql media.tar.gz projeto.tar.gz; do
  [ -f "$PACOTE/$parte" ] || { log "ERRO: o backup não tem $parte"; exit 1; }
done
sed -n '2,3p' "$PACOTE/LEIAME.txt" 2>/dev/null | sed 's/^/    /'

log "2/5 Configuração..."
if [ -f .env ]; then
  log "    .env já existe: mantido"
else
  tar xzf "$PACOTE/projeto.tar.gz" ./.env
  log "    .env recuperado do backup"
fi
set -a; . ./.env; set +a

log "3/5 Banco: subindo o container e esperando ficar pronto..."
docker compose up -d db
for _ in $(seq 1 30); do
  docker compose exec -T db pg_isready -h localhost -U "$POSTGRES_USER" -d postgres >/dev/null 2>&1 && break
  sleep 2
done
docker compose stop web >/dev/null 2>&1 || true
log "    recriando o banco $POSTGRES_DB e carregando banco.sql..."
docker compose exec -T db psql -q -U "$POSTGRES_USER" -d postgres \
  -c "DROP DATABASE IF EXISTS \"$POSTGRES_DB\" WITH (FORCE);" \
  -c "CREATE DATABASE \"$POSTGRES_DB\" OWNER \"$POSTGRES_USER\";"
docker compose exec -T db psql -q -v ON_ERROR_STOP=1 -U "$POSTGRES_USER" -d "$POSTGRES_DB" \
  < "$PACOTE/banco.sql" > /dev/null

log "4/5 Imagens: devolvendo o conteúdo do volume ${PROJETO}_media..."
# Usamos a própria imagem da aplicação: assim os arquivos voltam com o dono certo (usuário app)
docker compose build -q web
docker compose run --rm --no-deps -T --entrypoint sh web \
  -c 'find /app/media -mindepth 1 -delete && tar xzf - -C /app/media' < "$PACOTE/media.tar.gz"
log "    $(docker compose run --rm --no-deps -T --entrypoint sh web -c 'find /app/media -type f | wc -l') arquivo(s) de imagem restaurado(s)"

log "5/5 Subindo a aplicação..."
docker compose up -d web
log "==== Restore concluído. Acesse http://localhost:${WEB_PORT:-8000} ===="
