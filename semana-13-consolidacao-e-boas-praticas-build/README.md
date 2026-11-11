# Consolidação e Boas Práticas de Build

**Objetivo:** fechar o bloco de Dockerfile com três boas práticas de build (juntar `RUN` e limpar cache de pacotes, ordenar instruções para aproveitar o cache e usar `.dockerignore`) e abrir espaço para tirar dúvidas do bloco.

**Ambiente:** um computador Linux com Docker por equipe.

## Conteúdo
- Peso de cada camada com `docker history`.
- `RUN` encadeado com `&&` e `rm -rf /var/lib/apt/lists/*`.
- Ordem das instruções: dependências antes do código.
- Contexto de build e `.dockerignore` (não levar arquivos grandes nem segredos para a imagem).

## Atividades
| Atividade | Arquivo | Resultado esperado |
|---|---|---|
| Otimizando um Dockerfile | `atividade_otimizacao_build.md` | Imagem otimizada pelo menos 100 MB menor, sem o `.env` dentro e com o `RUN` reaproveitado do cache ao mudar o site. |
| Tira-dúvidas do bloco Dockerfile | — | Equipes que não concluíram as atividades anteriores de Dockerfile terminam agora; dúvidas coletivas sobre cache, `CMD` x `ENTRYPOINT`, `COPY` x `ADD` e erros de build. |

## Material de apoio
- `Slides_Semana_13_Otimizacao_Build.pdf`
