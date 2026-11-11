# Compose Avançado e Revisão para a AP2

**Objetivo:** completar o Docker Compose com `.env`, `healthcheck`, `depends_on` e `build:`, e revisar o conteúdo da AP2 (Volumes, Dockerfile, Redes e Compose).

**Ambiente:** um computador Linux com Docker (plugin `docker compose`) por equipe.

## Conteúdo
- Variáveis no arquivo `.env` e o modelo `.env.example` (senhas fora do Git).
- `healthcheck` para saber quando o banco está pronto.
- `depends_on` com `condition: service_healthy`.
- `build:` para construir a imagem pelo próprio Compose; `up -d --build`.

## Atividades
| Atividade | Arquivo | Resultado esperado |
|---|---|---|
| Compose avançado | `lab-avancado/roteiro_pratico.md` | Sem `.env` o banco não sobe; com `.env` o banco fica `(healthy)` antes dos outros serviços; o Adminer conecta usando o servidor `banco`; trocar a porta no `.env` recria só o site. |
| Revisão: encontre e corrija o erro | `atividade_revisao_erros.md` (gabarito em `gabarito_atividade_revisao_erros.md`) | Oito trechos com erro identificados, reproduzidos no computador e corrigidos. |
| Kahoot de revisão (25 questões) | `kahoot-revisao-ap2.md` | Revisão com gabarito. |

## Avaliação AP2
- `provas/Prova_AP2_A.md`, `provas/Prova_AP2_B.md` e `provas/Gabarito_AP2.md`.

## Material de apoio
- `Slides_Semana_16_Compose_Avancado_AP2.pdf`
