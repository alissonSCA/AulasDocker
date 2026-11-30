# Troubleshooting e Trabalho Final

**Objetivo:** diagnosticar containers com problema usando códigos de saída, logs e `inspect`, e lançar o Trabalho Final da disciplina.

**Ambiente:** um computador Linux com Docker (plugin `docker compose`) por equipe.

## Conteúdo
- Códigos de saída: `0`, `1`, `127`, `137` (OOMKilled).
- `docker logs`, `docker inspect --format`, `docker stats`, `docker top`.
- Limites `--memory` e políticas de `restart`.
- Erros de porta ocupada e de rede/nome de serviço.

## Atividades
| Atividade | Arquivo | Resultado esperado |
|---|---|---|
| Caça ao Bug | `atividade_caca_ao_bug.md` | Seis defeitos provocados, diagnosticados com o comando certo e corrigidos (tabela da equipe preenchida). |
| Trabalho Final | [`../trabalho-final/`](../trabalho-final) | Sistema Django + PostgreSQL implantado, backup agendado no cron, cópia no Google Drive e restore ao vivo (equipes de 2 a 4, entrega e apresentação até 11/12/2026). |

## Material de apoio
- `guia_troubleshooting.md`: comandos e tabela de códigos de saída.
- `Slides_Semana_19_Troubleshooting_Projeto.pdf`
