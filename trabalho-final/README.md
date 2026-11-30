# Trabalho Final — Implantar, agendar o backup e restaurar um sistema Django

> **Trabalho em equipe de 2 a 4 pessoas (ideal: 3).** Entrega **e** apresentação **até 11/12/2026 (sexta-feira)**.

## Objetivo

Colocar no ar um sistema web completo com Docker e garantir que ele **sobrevive a um desastre**:

1. a aplicação e o banco rodam em **containers separados**, numa **rede Docker própria**;
2. um **backup completo** (banco + imagens enviadas + projeto) roda **sozinho de madrugada** pelo `cron`;
3. cada backup vai também para o **Google Drive** da equipe;
4. a equipe **registra** (prints ou vídeo curto) o sistema sendo **destruído e restaurado** e apresenta essas evidências.

## Equipes

- De **2 a 4** integrantes; o tamanho ideal é **3** (uma pessoa puxa o ambiente, outra o backup e o cron, outra o Drive e o restore, e todos entendem tudo).
- Equipe com 1 pessoa ou com mais de 4 só com autorização do professor.
- Todos os integrantes apresentam.

## Escolha o projeto

Os cinco sistemas já vêm prontos, na pasta [`projetos/`](projetos). Cada equipe escolhe **um** e avisa o professor.

| Projeto | Pasta | O que é | Porta |
|---|---|---|:---:|
| 🍥 **AnimeList** | [`projetos/animelist`](projetos/animelist) | Catálogo de animes com lista pessoal, notas, resenhas e ranking da turma | 8001 |
| ⚡ **Pokédex & Times** | [`projetos/pokedex`](projetos/pokedex) | Pokédex com tipos, montagem de times de até 6 e batalhas entre times | 8002 |
| 🎤 **Fã-clube Musical** | [`projetos/faclube`](projetos/faclube) | Artistas, discografia, agenda de shows e votação da música da semana | 8003 |
| 📒 **Álbum de Figurinhas** | [`projetos/figurinhas`](projetos/figurinhas) | Pacotinhos diários, repetidas e mercado de trocas entre colecionadores | 8004 |
| 🔮 **Gacha Quest** | [`projetos/gacha`](projetos/gacha) | RPG de coleção com invocações, raridades, equipe de heróis e Torre | 8005 |

Todos usam **Django + Gunicorn** no container `web` e **PostgreSQL 16** no container `db`. Todos têm **upload de imagens**,
para que o backup precise guardar mais do que o banco.

## O que já vem pronto e o que a equipe faz

**Pronto:** o código Django, o `Dockerfile`, o `docker-compose.yml`, o `entrypoint.sh` e os scripts `backup.sh` e `restore.sh`.

**A equipe completa (marcado com `TODO (equipe)`):**

| Onde | O quê |
|---|---|
| `.env` | Senhas, `SECRET_KEY` e o destino no Google Drive |
| `docker-compose.yml` | A política de reinício dos serviços |
| `scripts/backup.sh` | O envio do backup para o Google Drive com o `rclone` |
| `crontab` | A linha que agenda o backup para a madrugada |

E, principalmente: **entender cada peça** para explicar na apresentação.

## Requisitos obrigatórios

| # | Requisito | Como provar |
|:---:|---|---|
| R1 | Ambiente sobe com `docker compose up -d --build` | `docker compose ps`: `db (healthy)` e `web Up` |
| R2 | Aplicação e banco em containers separados, na rede `<projeto>-net` | `docker network inspect <projeto>-net` |
| R3 | O banco **não** publica porta no computador | Coluna `PORTS` vazia para o `db` |
| R4 | Dados em volumes nomeados (`<projeto>_pgdata` e `<projeto>_media`) | `docker volume ls` |
| R5 | Senhas fora do código e da imagem (`.env`) | `.env` no `.gitignore` e no `.dockerignore` |
| R6 | Containers voltam sozinhos se o computador reiniciar | `restart: unless-stopped` nos dois serviços |
| R7 | Backup completo: banco + imagens + projeto num arquivo com data | `./scripts/backup.sh` e `tar tzf` do arquivo |
| R8 | Backup agendado no `cron` **de madrugada**, com log | `crontab -l` e `logs/backup.log` |
| R9 | Backup enviado ao Google Drive da equipe | `rclone ls` e a pasta aberta em drive.google.com |
| R10 | Restore completo após um desastre (não só do banco) | Prints ou vídeo: dados **e** imagens de volta |

## Entrega (até 11/12/2026)

1. Preencher o [`modelo-entrega.md`](modelo-entrega.md) e enviar pelo canal combinado com o professor.
2. **Compartilhar com o professor** (somente leitura) a pasta do Google Drive onde os backups chegam.
3. Apresentar as evidências seguindo o [`roteiro-apresentacao.md`](roteiro-apresentacao.md). Nada precisa ser feito ao vivo.

## Materiais

| Material | Para quê |
|---|---|
| [`Slides_Trabalho_Final.pdf`](Slides_Trabalho_Final.pdf) | Apresentação do trabalho, do crontab e do backup no Drive |
| [`guia-crontab.md`](guia-crontab.md) | Como agendar tarefas com o `cron` |
| [`guia-google-drive.md`](guia-google-drive.md) | Como configurar o `rclone` com o Google Drive (grátis, sem cartão) |
| [`guia-backup-restore.md`](guia-backup-restore.md) | O que entra no backup, como restaurar e os cenários de desastre |
| [`rubrica.md`](rubrica.md) | Critérios e pesos da avaliação |
| [`roteiro-apresentacao.md`](roteiro-apresentacao.md) | Ordem da apresentação e checklist |
| `projetos/<projeto>/README.md` | Passo a passo do projeto escolhido |

## Antes de começar (computador da equipe)

```bash
docker version && docker compose version     # Docker e Compose instalados
docker pull python:3.12-slim                 # imagens usadas
docker pull postgres:16-alpine
docker pull alpine:3.20
```

O computador precisa de **Linux com Docker**, do `cron` (já vem no Ubuntu) e do `rclone` (instalação no guia do Google Drive).
