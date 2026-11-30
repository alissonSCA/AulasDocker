# Preparação dos computadores das equipes

Todas as atividades práticas supõem **um computador Linux com Docker por equipe**. Antes das aulas práticas, confira em cada computador:

## 1. Docker e Compose instalados

```bash
docker version
docker compose version
```

**✅ Resultado esperado:** os dois comandos mostram as versões, sem erro. Se o segundo falhar, instale o pacote `docker-compose-plugin`.

## 2. Usuário pode usar o Docker sem `sudo` (opcional)

```bash
sudo usermod -aG docker $USER
# encerre a sessão e entre de novo
docker run --rm hello-world
```

**✅ Resultado esperado:** `Hello from Docker!`. Se preferir não fazer isso, os alunos usam `sudo` antes de cada comando `docker` (todas as atividades avisam).

## 3. Baixar as imagens com antecedência

Evita que a rede da sala fique lenta com todas as equipes baixando ao mesmo tempo.

```bash
for img in alpine alpine:3.19 alpine:3.20 ubuntu:22.04 nginx:alpine postgres:15-alpine postgres:16-alpine \
           python:3.12-slim adminer:4.8.1 golang:1.21 golang:1.21-alpine registry:2 hello-world; do
  docker pull "$img"
done
```

**✅ Resultado esperado:** `docker images` lista todas as imagens acima.

## 4. Ferramentas de linha de comando

```bash
curl --version
nano --version
```

**✅ Resultado esperado:** os dois comandos mostram a versão. Se faltar algum: `sudo apt install curl nano`.

## Imagens usadas por atividade

| Atividade | Imagens |
|---|---|
| Otimizando um Dockerfile | `ubuntu:22.04` |
| Redes no Docker | `alpine`, `nginx:alpine` |
| Docker Compose | `nginx:alpine`, `postgres:15-alpine` |
| Compose avançado | `nginx:alpine`, `postgres:15-alpine`, `adminer:4.8.1` |
| Revisão: encontre o erro | `ubuntu:22.04`, `alpine`, `nginx:alpine`, `postgres:15-alpine` |
| Multi-stage e segurança | `golang:1.21`, `golang:1.21-alpine`, `alpine:3.19` |
| Registry privado | `registry:2`, `alpine` |
| Caça ao Bug | `alpine`, `nginx:alpine` |
| Trabalho Final | `python:3.12-slim`, `postgres:16-alpine`, `alpine:3.20` |

## Trabalho Final: cron e rclone

```bash
systemctl status cron          # o serviço do cron precisa estar ativo
sudo -v ; curl https://rclone.org/install.sh | sudo bash   # ou: sudo apt install rclone
rclone version
```

**✅ Resultado esperado:** `cron` em `active (running)` e o `rclone version` mostrando a versão. O passo a passo do Google Drive está em [`trabalho-final/guia-google-drive.md`](trabalho-final/guia-google-drive.md).
