# Troubleshooting e Projeto Integrador

**Objetivo:** diagnosticar containers com problema usando códigos de saída, logs e `inspect`, e construir o Projeto Integrador da disciplina.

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
| Projeto Integrador | `projeto-integrador/especificacao_projeto.md` | Aplicação em 3 camadas subindo com `docker compose up -d --build` e passando nos testes da seção 3 da especificação. |
| Avaliação do projeto | `projeto-integrador/rubrica_avaliacao.md` | Critérios e pesos da banca. |

## Material de apoio
- `guia_troubleshooting.md`: comandos e tabela de códigos de saída.
- `Slides_Semana_19_Troubleshooting_Projeto.pdf`
