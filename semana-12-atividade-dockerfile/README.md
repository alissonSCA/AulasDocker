# Atividade de Dockerfile + Kahoot 2

Material de fixação para depois da aula de Dockerfile (`aula-dockerfile/`) e da prática de construir imagens (`docker-build-lab/`). As perguntas são diferentes das do primeiro Kahoot, e as questões mais aplicadas vêm de cenários (erros de build, cache, v1 → v2).

| Arquivo | Para quê |
|---|---|
| `Atividade_Dockerfile.pdf` | Folha do aluno (4 páginas A4, cerca de 50–60 min) com 9 partes: associar instruções, build × execução, completar lacunas, caça aos erros, cache e ordem, imagem × volume, V/F, escrever um Dockerfile + comandos, e 2 questões abertas |
| `Atividade_Dockerfile_Gabarito.md` | Gabarito comentado da atividade (**uso exclusivo do professor**) |
| `Quiz_Kahoot_Dockerfile_2.pdf` | **Arquivo para importar no Kahoot**: 33 perguntas, alternativas A–D, resposta correta e tempo (20/30 s) |
| `Quiz_Kahoot_Dockerfile_2.xlsx` | As mesmas 33 perguntas no layout de planilha do Kahoot (alternativa ao PDF) |
| `Quiz_Kahoot_2_Gabarito.md` | Gabarito comentado do quiz e passo a passo da importação |
| `fonte/` | `build_atividade.py` (HTML → PDF via Playwright) e `build_quiz.py` (gera PDF, xlsx e gabarito do quiz e checa os limites de 120/75 caracteres, os tempos e os termos proibidos) |

Distribuição do quiz: 13 de instruções, 10 de build, tags e imagens, 8 de cache e boas práticas e 2 de imagem × volume. A resposta correta está equilibrada entre A, B, C e D.

## Como importar o quiz

kahoot.com → **Create → Kahoot** → criar/importar a partir de arquivo → enviar `Quiz_Kahoot_Dockerfile_2.pdf`. Confira na pré-visualização se as perguntas e as respostas corretas vieram iguais ao PDF.

## Para alterar

Edite o script em `fonte/` e gere de novo, a partir desta pasta: `python3 fonte/build_atividade.py .` e `python3 fonte/build_quiz.py .`
