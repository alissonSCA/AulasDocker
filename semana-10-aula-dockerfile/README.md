# Aula: Dockerfile — Construindo Suas Próprias Imagens

Aula teórica que vem depois de Volumes (bind mount e named volume) e antes da prática do `docker-build-lab/`. Termina com um quiz no Kahoot.

| Arquivo | Para quê |
|---|---|
| `Slides_Dockerfile.pdf` | 27 slides (16:9): recapitulação → o problema → o que é um Dockerfile → FROM, RUN, COPY, WORKDIR, ENV, EXPOSE, CMD → `docker build` → “pense antes de ver” (editar depois do build) → cache e camadas → imagem × volume → `.dockerignore` → erros comuns → atividade → Kahoot |
| `Quiz_Kahoot_Dockerfile.pdf` | **Arquivo para importar no Kahoot**: as 30 perguntas, uma por bloco, com alternativas A–D, resposta correta e tempo |
| `Quiz_Kahoot_Dockerfile.xlsx` | As mesmas 30 perguntas no formato de planilha do Kahoot (alternativa ao PDF) (21 de Dockerfile + 9 de revisão: volumes, `docker run`/portas, SSH, grupo `docker`) |
| `Quiz_Kahoot_Gabarito.md` | Gabarito comentado (uso do professor) e passo a passo da importação |
| `fonte/` | Scripts que geram os slides (`build_slides.py`, HTML → PDF via Playwright) e o quiz em PDF e xlsx (`build_quiz.py`, com checagem dos limites de 120/75 caracteres do Kahoot) |

## Como importar o quiz

kahoot.com → **Create → Kahoot** → criar/importar a partir de arquivo → enviar `Quiz_Kahoot_Dockerfile.pdf`. Confira na pré-visualização se as perguntas e as respostas corretas vieram iguais ao PDF.

## Ordem sugerida

1. Slides 1–25 (≈ 50 min)
2. Prática no `docker-build-lab/` (roteiro impresso de lá)
3. Slide 26: Kahoot (≈ 15 min para 30 perguntas de 20–30 s)

Para alterar o conteúdo, edite o script em `fonte/` e gere de novo: `python3 build_slides.py .` e `python3 build_quiz.py .`
