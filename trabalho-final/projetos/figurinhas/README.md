# 📒 Álbum de Figurinhas

Álbum de figurinhas virtual com três coleções (Heróis dos Animes, Lendas do Futebol e a Turma Docker): **3 pacotinhos por dia**, figurinhas **comuns, brilhantes e lendárias**, **repetidas** e um **mercado de trocas** entre os colecionadores.

**Telas:** coleções com progresso · álbum com as figurinhas que faltam · abrir pacotinho · repetidas · mercado de trocas · propostas recebidas/feitas · ranking de colecionadores · criação de figurinha **com upload de imagem**.

**Porta padrão:** `8004`

---

## Como o ambiente é montado

```
 Computador da equipe (host)
 ┌────────────────────────────────────────────────────────────────────┐
 │  rede Docker: figurinhas-net                                          │
 │  ┌──────────────────────────┐        ┌──────────────────────────┐   │
 │  │ web  (Django + Gunicorn) │ ─────► │ db  (PostgreSQL 16)      │   │
 │  │ porta 8000               │  "db"  │ porta 5432 (só na rede)  │   │
 │  └────────────┬─────────────┘        └────────────┬─────────────┘   │
 │        volume figurinhas_media             volume figurinhas_pgdata     │
 └───────────────┼────────────────────────────────────────────────────┘
          localhost:8004  ◄── navegador
```

- **2 containers**: `web` (a aplicação) e `db` (o banco), cada um em seu container.
- **1 rede própria** (`figurinhas-net`): o `web` acha o banco pelo nome `db`.
- **O banco não tem porta publicada**: só quem está na rede chega nele.
- **2 volumes nomeados**: `figurinhas_pgdata` (dados do banco) e `figurinhas_media` (imagens enviadas pelos usuários).

## Arquivos

| Arquivo | Para que serve |
|---|---|
| `docker-compose.yml` | Descreve os dois serviços, a rede e os volumes |
| `Dockerfile` | Receita da imagem da aplicação |
| `entrypoint.sh` | Roda ao iniciar o `web`: migrações, administrador e dados iniciais |
| `.env.example` | Modelo das configurações e senhas (vira o `.env`) |
| `scripts/backup.sh` | Backup completo: banco + imagens + projeto, com envio ao Google Drive |
| `scripts/restore.sh` | Restaura tudo a partir de um arquivo de backup |
| `scripts/crontab.exemplo` | Modelo da linha do cron que agenda o backup |
| `album/` | Código Django da aplicação (modelos, telas, regras) |

## O que a equipe precisa completar (`TODO`)

Procure os `TODO (equipe)` com `grep -rn "TODO" .`:

1. **`.env`**: `SECRET_KEY`, senha do administrador, senha do banco e `RCLONE_DESTINO`.
2. **`docker-compose.yml`**: a política de reinício dos dois serviços.
3. **`scripts/backup.sh`**: o envio para o Google Drive (função `enviar_para_drive`).
4. **crontab**: a linha que agenda o backup para a madrugada (modelo em `scripts/crontab.exemplo`).

---

## Passo a passo

### 1. Configurar

```bash
cp .env.example .env
nano .env                    # troque os valores marcados com TODO
```

**✅ Resultado esperado:** `cat .env` mostra as senhas da equipe (e nenhum `troque-esta-...`).

### 2. Subir o ambiente

```bash
docker compose up -d --build
docker compose ps
```

**✅ Resultado esperado:** `db` aparece como `(healthy)` e `web` como `Up`. Abra **http://localhost:8004** no navegador.
O administrador (usuário e senha do `.env`) entra em **http://localhost:8004/admin/**.

> A primeira subida carrega dados de exemplo. Cadastre também dados da equipe **com imagens**: são eles que vão provar que o backup funciona.

### 3. Conferir rede e volumes

```bash
docker network inspect figurinhas-net --format '{{range .Containers}}{{.Name}} {{end}}'
docker volume ls | grep figurinhas
docker compose exec web python -c "import socket; print(socket.gethostbyname('db'))"
```

**✅ Resultado esperado:** os dois containers na rede `figurinhas-net`, os dois volumes listados e o IP do banco impresso.

### 4. Fazer um backup manual

```bash
./scripts/backup.sh
ls -lh backups/
```

**✅ Resultado esperado:** um arquivo `backups/backup_figurinhas_AAAA-MM-DD_HHMM.tar.gz`. Para ver o que tem dentro:
`tar tzf backups/<arquivo>.tar.gz`. Devem aparecer `banco.sql`, `media.tar.gz`, `projeto.tar.gz` e `LEIAME.txt`.

### 5. Enviar para o Google Drive

Siga o **[guia do Google Drive](../../guia-google-drive.md)** para configurar o `rclone`. Depois complete o `TODO` da função
`enviar_para_drive` em `scripts/backup.sh` e rode o backup de novo.

**✅ Resultado esperado:** a última etapa do backup mostra `no Drive agora: N backup(s)` e o arquivo aparece em drive.google.com.

### 6. Agendar no cron (madrugada)

Siga o **[guia do crontab](../../guia-crontab.md)** e o modelo `scripts/crontab.exemplo`.

```bash
crontab -e      # adicione a linha da equipe
crontab -l      # confira
```

**✅ Resultado esperado:** no dia seguinte, `logs/backup.log` mostra a execução da madrugada e há um backup novo no Drive.

### 7. Restaurar

```bash
./scripts/restore.sh backups/backup_figurinhas_AAAA-MM-DD_HHMM.tar.gz
```

O script pede confirmação (digite `SIM`), recria o banco, devolve as imagens e sobe a aplicação.
Se o arquivo não estiver no computador, ele tenta baixar do Google Drive. Os cenários de desastre que a equipe deve demonstrar
estão no **[guia de backup e restore](../../guia-backup-restore.md)**.

---

## Comandos úteis

| Situação | Comando |
|---|---|
| Ver os logs da aplicação | `docker compose logs -f web` |
| Entrar no container da aplicação | `docker compose exec web sh` |
| Abrir o banco no terminal | `docker compose exec db psql -U figurinhas -d figurinhas` |
| Recarregar os dados de exemplo | `docker compose exec web python manage.py seed` |
| Parar tudo (mantém os dados) | `docker compose down` |
| Apagar tudo, inclusive os dados | `docker compose down -v` ⚠️ |
| Mudou o código? | `docker compose up -d --build` |

## Problemas comuns

| Sintoma | Causa provável | Correção |
|---|---|---|
| `web` reinicia com erro de senha do banco | O volume do banco foi criado com outra senha | Volte a senha antiga no `.env` ou `docker compose down -v` (apaga os dados) |
| Página com "Bad Request (400)" | Endereço não está em `ALLOWED_HOSTS` | Acrescente o endereço no `.env` e `docker compose up -d` |
| Erro CSRF ao enviar formulário | Endereço não está em `CSRF_TRUSTED_ORIGINS` | Acrescente `http://<endereço>:8004` no `.env` |
| `port is already allocated` | Outra coisa usa a porta 8004 | Troque `WEB_PORT` no `.env` |
| Backup no cron não roda | Caminho relativo ou script sem permissão | Use caminho absoluto e `chmod +x scripts/*.sh` |
| `rclone: command not found` no cron | rclone instalado fora do `PATH` do script | `which rclone` e confira se a pasta está no `PATH` do `backup.sh` |
