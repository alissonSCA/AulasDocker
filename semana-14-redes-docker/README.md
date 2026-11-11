# Redes no Docker

**Objetivo:** entender a diferença entre a rede `bridge` padrão e as redes criadas pelo usuário, e fazer containers se comunicarem pelo nome sem publicar portas.

**Ambiente:** um computador Linux com Docker por equipe.

## Conteúdo
- Drivers de rede: `bridge`, `host`, `none`.
- Por que a `bridge` padrão não resolve nomes de containers.
- `docker network create`, `inspect`, `connect` e `disconnect`.
- DNS embutido em redes criadas pelo usuário e isolamento entre redes.
- Diferença entre comunicação interna (mesma rede) e acesso externo (`-p`).

## Atividades
| Atividade | Arquivo | Resultado esperado |
|---|---|---|
| Comunicação por nome e isolamento | `lab-redes/roteiro_pratico.md` | `ping` por nome falha na rede padrão e funciona na rede da equipe; um container acessa o Nginx por `http://api` sem `-p`; containers em redes diferentes não se enxergam. |
| Kahoot de Redes (20 questões) | `kahoot-redes.md` | Revisão com gabarito comentado. |

## Material de apoio
- `Slides_Semana_14_Redes_Docker.pdf`
