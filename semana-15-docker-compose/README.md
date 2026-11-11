# Introdução ao Docker Compose

**Objetivo:** descrever vários serviços em um único arquivo `docker-compose.yml` e operar a stack com poucos comandos, incluindo um banco de dados com volume nomeado.

**Ambiente:** um computador Linux com Docker (plugin `docker compose`) por equipe.

## Conteúdo
- Regras do YAML: indentação só com espaços, listas com `-`, pares chave-valor.
- Estrutura do Compose: `services`, `image`, `ports`, `environment`, `volumes`, `networks`.
- `docker compose up -d`, `ps`, `logs`, `exec`, `down` e `down -v`.
- Rede criada automaticamente e nomes dos containers (`<pasta>-<serviço>-1`).

## Atividades
| Atividade | Arquivo | Resultado esperado |
|---|---|---|
| Do primeiro serviço à stack Web + PostgreSQL | `lab-compose/roteiro_pratico.md` | Dois serviços se acham pelo nome; o site muda ao vivo pelo bind mount; o dado do banco sobrevive ao `down` e some com `down -v`. |

## Arquivos
- `lab-compose/docker-compose.yml` e `lab-compose/html/index.html`: stack de exemplo comentada.
- `Slides_Semana_15_Docker_Compose.pdf`
