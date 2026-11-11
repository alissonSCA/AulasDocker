# Multi-stage Builds e Segurança de Imagens

**Objetivo:** produzir imagens de produção pequenas (multi-stage) e seguras (usuário não-root, tags fixas, sem segredos na imagem).

**Ambiente:** um computador Linux com Docker por equipe.

## Conteúdo
- O problema da imagem com o compilador dentro.
- Vários `FROM`, `FROM ... AS builder` e `COPY --from=builder`.
- Bases `alpine` e `scratch`.
- Riscos de rodar como root; `adduser` e `USER`.
- Tags fixas em vez de `:latest`; `.dockerignore` para não vazar `.env` e chaves.

## Atividades
| Atividade | Arquivo | Resultado esperado |
|---|---|---|
| Multi-stage e imagem não-root | `roteiro_laboratorio_otimizacao.md` | Imagem tradicional com ~800 MB x multi-stage com ~15 MB; `id` mostra `root` na tradicional e `appuser` na multi-stage; desafio com `scratch` abaixo de 10 MB. |

## Arquivos
- `exemplos/main.go`, `exemplos/Dockerfile.tradicional`, `exemplos/Dockerfile.multistage`
- `Slides_Semana_17_MultiStage_Seguranca.pdf`

> A prova da AP2 está em `../semana-16-compose-avancado-e-ap2/provas/`.
