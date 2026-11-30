#!/usr/bin/env bash
# =============================================================================
#  Backup COMPLETO do Álbum de Figurinhas
#  Gera um único arquivo backups/backup_figurinhas_AAAA-MM-DD_HHMM.tar.gz com:
#    banco.sql        -> todo o banco PostgreSQL (pg_dump)
#    media.tar.gz     -> as imagens enviadas pelos usuários (volume figurinhas_media)
#    projeto.tar.gz   -> código, docker-compose.yml, Dockerfile e .env
#    LEIAME.txt       -> quando, onde e como o backup foi feito
#
#  Uso manual:  ./scripts/backup.sh
#  No cron:     veja scripts/crontab.exemplo
# =============================================================================
set -euo pipefail

# O cron roda com um PATH mínimo. Aqui dizemos onde procurar docker e rclone.
export PATH="/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin"

# Vai para a pasta do projeto (a pasta acima de scripts/), de onde quer que tenha sido chamado.
PASTA_PROJETO="$(cd "$(dirname "$0")/.." && pwd)"
cd "$PASTA_PROJETO"

log() { echo "[$(date '+%Y-%m-%d %H:%M:%S')] $*"; }
trap 'log "ERRO na linha $LINENO: backup NÃO concluído"' ERR

if [ ! -f .env ]; then
  log "ERRO: arquivo .env não encontrado em $PASTA_PROJETO"
  exit 1
fi
set -a; . ./.env; set +a

PROJETO="figurinhas"
RETENCAO="${BACKUP_RETENCAO:-7}"
DATA="$(date +%Y-%m-%d_%H%M)"
NOME="backup_${PROJETO}_${DATA}"
PASTA_BACKUPS="$PASTA_PROJETO/backups"
ARQUIVO="$PASTA_BACKUPS/$NOME.tar.gz"
TMP="$(mktemp -d)"
trap 'rm -rf "$TMP"' EXIT
mkdir -p "$PASTA_BACKUPS" "$PASTA_PROJETO/logs" "$TMP/$NOME"

# -----------------------------------------------------------------------------
enviar_para_drive() {
  # TODO (equipe): depois de configurar o rclone (guia-google-drive.md):
  #   1. apague a linha "log AVISO ... return 0" logo abaixo;
  #   2. descomente as duas linhas do rclone e troque ______ pela variável
  #      do .env que guarda o destino no Drive.
  log "AVISO: envio ao Google Drive ainda não configurado (veja o TODO em backup.sh)"; return 0
  # rclone copy "$1" ______ --log-level INFO
  # log "    no Drive agora: $(rclone lsf ______ | grep -c "^backup_${PROJETO}_") backup(s)"
}
# -----------------------------------------------------------------------------

log "==== Backup de $PROJETO iniciado ===="

if ! docker compose ps --status running --services | grep -qx db; then
  log "ERRO: o container do banco não está rodando (suba com: docker compose up -d)"
  exit 1
fi

log "1/5 Banco: exportando com pg_dump..."
docker compose exec -T db pg_dump -U "$POSTGRES_USER" -d "$POSTGRES_DB" \
  --no-owner --clean --if-exists > "$TMP/$NOME/banco.sql"
log "    banco.sql: $(du -h "$TMP/$NOME/banco.sql" | cut -f1)"

log "2/5 Imagens: compactando o volume ${PROJETO}_media..."
# Um container temporário monta o volume (somente leitura) e manda o tar pela saída padrão.
docker run --rm -v "${PROJETO}_media:/dados:ro" alpine:3.20 \
  tar czf - -C /dados . > "$TMP/$NOME/media.tar.gz"
log "    media.tar.gz: $(du -h "$TMP/$NOME/media.tar.gz" | cut -f1)"

log "3/5 Projeto: código, compose, Dockerfile e .env..."
tar czf "$TMP/$NOME/projeto.tar.gz" --exclude='./backups/*' --exclude='./logs/*' \
  --exclude=./.git --exclude='__pycache__' --exclude=./db.sqlite3 .
log "    projeto.tar.gz: $(du -h "$TMP/$NOME/projeto.tar.gz" | cut -f1)"

cat > "$TMP/$NOME/LEIAME.txt" <<EOF
Backup do $PROJETO
Data .......: $(date '+%d/%m/%Y %H:%M:%S')
Computador .: $(hostname)
Usuário ....: $(whoami)
Pasta ......: $PASTA_PROJETO
Imagem web .: $(docker image inspect "${PROJETO}-web:1.0" --format '{{.Id}}' 2>/dev/null || echo "não encontrada")

Para restaurar:  ./scripts/restore.sh $NOME.tar.gz
EOF

log "4/5 Empacotando e aplicando retenção (manter os $RETENCAO mais recentes)..."
tar czf "$ARQUIVO" -C "$TMP" "$NOME"
log "    criado: backups/$NOME.tar.gz ($(du -h "$ARQUIVO" | cut -f1))"
ls -1t "$PASTA_BACKUPS"/backup_"${PROJETO}"_*.tar.gz | tail -n +"$((RETENCAO + 1))" | while read -r velho; do
  rm -f -- "$velho" && log "    removido backup antigo: $(basename "$velho")"
done

log "5/5 Google Drive..."
enviar_para_drive "$ARQUIVO"

log "==== Backup concluído: backups/$NOME.tar.gz ===="
