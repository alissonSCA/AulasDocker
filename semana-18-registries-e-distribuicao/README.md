# Registries e Distribuição de Imagens

**Objetivo:** entender o nome completo de uma imagem, versionar com tags e operar um registry privado.

**Ambiente:** um computador Linux com Docker (plugin `docker compose`) e `curl` por equipe.

## Conteúdo
- Anatomia do nome: `[registry[:porta]/][namespace/]repositório[:tag]`.
- Versionamento com tags (`1.0.0`, `1.1.0`, `latest`) e por que não depender só de `latest`.
- `docker tag`, `push`, `pull`; API do registry (`/v2/_catalog`, `/tags/list`).
- Docker Hub (`docker login` com conta pessoal) como extra opcional.

## Atividades
| Atividade | Arquivo | Resultado esperado |
|---|---|---|
| Tags e registry privado | `lab-registry/roteiro_distribuicao.md` | Registry respondendo `{}` na porta 5000; catálogo com `equipe/app-go` e tags `1.0.0` e `latest`; imagem apagada localmente e baixada de volta do registry ao rodar. |
| Kahoot 03 — Multi-stage, Segurança e Registries (20 questões) | `kahoot-distribuicao-e-seguranca.md` | Revisão com gabarito. |

## Arquivos
- `lab-registry/docker-compose.yml`: registry `registry:2` com volume.
- `Slides_Semana_18_Registries_Distribuicao.pdf`
