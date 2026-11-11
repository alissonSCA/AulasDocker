#!/usr/bin/env python3
"""Gera o quiz 2 (Dockerfile na prática) no formato de importação de planilha do Kahoot + gabarito comentado.

Layout = modelo oficial do Kahoot (KahootQuizTemplate.xlsx): instruções nas
linhas 1-7, cabeçalho na linha 8, perguntas a partir da linha 9 (coluna A = nº,
B = pergunta, C-F = respostas 1-4, G = tempo, H = resposta(s) correta(s)).
Limites: pergunta ≤ 120 caracteres, resposta ≤ 75, tempo ∈ {5,10,20,30,60,90,120,240}.
"""
import sys, pathlib, collections
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment

OUT = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".")

# (tema, pergunta, [respostas], índice_correto (1-4), tempo, explicação)
Q = [
 # ---------------- Instruções ----------------
 ("Instruções", "Qual instrução você usaria para instalar o pacote curl dentro da imagem?",
  ["RUN", "CMD", "COPY", "EXPOSE"], 1, 20,
  "RUN roda comandos no build, como apt-get install -y curl."),
 ("Instruções", "Qual destas linhas é um comentário em um Dockerfile?",
  ["# instala o nginx", "// instala o nginx", "-- instala o nginx", "/* instala o nginx */"], 1, 20,
  "Linhas que começam com # são ignoradas pelo Docker."),
 ("Instruções", "Qual destas NÃO é uma instrução de Dockerfile?",
  ["START", "FROM", "WORKDIR", "EXPOSE"], 1, 20,
  "Não existe START. O que roda ao iniciar é o CMD (ou o ENTRYPOINT)."),
 ("Instruções", "Um Dockerfile tem dois CMD. Qual deles vale?",
  ["Só o último", "Só o primeiro", "Os dois, um depois do outro", "Nenhum: o build dá erro"], 1, 20,
  "Só o último CMD do arquivo tem efeito."),
 ("Instruções", "Depois de WORKDIR /app, para onde COPY . . leva os arquivos?",
  ["Para /app, dentro da imagem", "Para a raiz / da imagem", "Para a pasta home do usuário", "De volta para o host"], 1, 20,
  "O segundo ponto é o diretório atual da imagem, ou seja, o WORKDIR."),
 ("Instruções", "Em COPY . . o que é o PRIMEIRO ponto?",
  ["A pasta do contexto do build, no host", "A pasta raiz da imagem", "O WORKDIR da imagem", "O próprio Dockerfile"], 1, 30,
  "Origem = contexto (host). Destino = diretório atual da imagem."),
 ("Instruções", "WORKDIR /app, mas a pasta /app não existe na imagem base. O que acontece?",
  ["O Docker cria a pasta /app", "O build falha", "Usa a pasta /app do host", "A instrução é ignorada"], 1, 20,
  "WORKDIR cria a pasta se ela não existir."),
 ("Instruções", "O Dockerfile tem ENV PORTA=3000. Como esse valor aparece no container?",
  ["Como a variável de ambiente PORTA", "Como um arquivo chamado PORTA", "Como a porta 3000 publicada no host", "Não aparece: só vale no build"], 1, 30,
  "Variáveis de ENV ficam disponíveis no build e em todo container da imagem."),
 ("Instruções", "Além de copiar, qual instrução também descompacta um .tar local automaticamente?",
  ["ADD", "COPY", "WORKDIR", "CMD"], 1, 20,
  "ADD faz o que o COPY faz e mais (URL, .tar). Na dúvida, prefira COPY."),
 ("Instruções", "Qual é o formato preferido para escrever o CMD?",
  ["CMD [\"nginx\", \"-g\", \"daemon off;\"]", "CMD = nginx -g daemon off", "CMD (nginx, daemon off)", "CMD: nginx; daemon off"], 1, 30,
  "O formato de lista (exec), entre colchetes e com aspas duplas."),
 ("Instruções", "Você roda docker run minha-img:v1 bash. O que acontece com o CMD da imagem?",
  ["É substituído pelo bash", "Roda antes do bash", "Roda depois do bash", "Dá erro: o CMD é obrigatório"], 1, 30,
  "Um comando no final do docker run troca o CMD."),
 ("Instruções", "Qual a principal diferença entre ENTRYPOINT e CMD?",
  ["ENTRYPOINT é fixo; o CMD pode ser trocado no docker run", "São idênticos", "ENTRYPOINT roda no build", "CMD só funciona em imagens Python"], 1, 30,
  "Os dois rodam ao iniciar, mas o ENTRYPOINT não é trocado por um comando no docker run."),
 ("Instruções", "Depois de EXPOSE 80, o que liga a porta 8080 do host à 80 do container?",
  ["O -p 8080:80 no docker run", "Um EXPOSE 8080 a mais", "ENV PORTA=8080", "Nada: o EXPOSE já faz isso"], 1, 30,
  "EXPOSE documenta; quem publica é o -p host:container."),
 # ---------------- Build, tags e imagens ----------------
 ("Build e imagens", "Em docker build -t loja:v2 . qual é a TAG da imagem?",
  ["v2", "loja", ".", "build"], 1, 20,
  "nome:tag. O nome é loja; a tag é v2."),
 ("Build e imagens", "Qual a ordem certa para colocar uma imagem própria no ar?",
  ["Escrever o Dockerfile → docker build → docker run", "docker run → docker build → Dockerfile", "docker build → Dockerfile → docker run", "Dockerfile → docker run → docker build"], 1, 20,
  "Receita → prato pronto (imagem) → prato servido (container)."),
 ("Build e imagens", "Quando a imagem do FROM é baixada, se ainda não existe na máquina?",
  ["Durante o docker build", "Só no docker ps", "Quando o container é removido", "Nunca: é preciso baixar à mão"], 1, 30,
  "O build baixa a imagem base automaticamente do Docker Hub."),
 ("Build e imagens", "O build mostrou “requires exactly 1 argument”. O que provavelmente faltou?",
  ["O ponto (.) do contexto no final", "A instrução EXPOSE", "A tag latest", "O CMD"], 1, 30,
  "docker build -t nome:tag .  ← o ponto é o contexto."),
 ("Build e imagens", "O build diz que não encontrou o index.html no COPY. Causa mais provável:",
  ["O arquivo não está na pasta do contexto do build", "Faltou EXPOSE 80", "A porta 8080 está ocupada", "O container já está rodando"], 1, 30,
  "O COPY só enxerga o que está dentro do contexto (a pasta do ponto)."),
 ("Build e imagens", "Você criou loja:v2. O que acontece com a imagem loja:v1?",
  ["Continua existindo até você removê-la", "É apagada automaticamente", "Vira um volume", "É atualizada para ficar igual à v2"], 1, 30,
  "Cada tag é uma imagem. docker images mostra as duas."),
 ("Build e imagens", "Um container roda a v1. Você construiu a v2. O container passa a usar a v2?",
  ["Não: é preciso recriar o container com a v2", "Sim, na hora", "Sim, depois de 1 minuto", "Só se o Dockerfile tiver EXPOSE"], 1, 30,
  "O container foi criado a partir da v1. Remova-o e rode um novo com a v2."),
 ("Build e imagens", "Qual comando remove uma IMAGEM (e não um container)?",
  ["docker rmi loja:v1", "docker rm loja:v1", "docker stop loja:v1", "docker volume rm loja:v1"], 1, 20,
  "rmi = remove image. docker rm remove containers."),
 ("Build e imagens", "Qual comando mostra as camadas de uma imagem e as instruções que as criaram?",
  ["docker history loja:v1", "docker ps -a", "docker logs loja:v1", "docker volume ls"], 1, 20,
  "docker history lista as camadas da imagem."),
 ("Build e imagens", "Qual comando lista as variáveis de ambiente dentro do container meusite?",
  ["docker exec meusite env", "docker build meusite env", "docker images meusite", "docker history meusite"], 1, 30,
  "docker exec roda um comando dentro de um container que já está rodando."),
 # ---------------- Cache e boas práticas ----------------
 ("Cache e boas práticas", "Você rodou docker build duas vezes sem mudar nada. O que acontece na 2ª?",
  ["Tudo vem do cache (CACHED) e termina rápido", "Tudo é refeito do zero", "Dá erro: a imagem já existe", "A imagem antiga é apagada"], 1, 30,
  "Nada mudou, então todas as camadas são reaproveitadas."),
 ("Cache e boas práticas", "Você mudou só a linha FROM. O que o próximo build refaz?",
  ["Todas as linhas", "Só a linha do FROM", "Só a linha do CMD", "Nada: usa o cache"], 1, 30,
  "Tudo abaixo da primeira linha alterada é refeito. O FROM é a primeira."),
 ("Cache e boas práticas", "Para aproveitar o cache, onde deve ficar o RUN que instala as bibliotecas?",
  ["Antes do COPY do código", "Depois do COPY do código", "Depois do CMD", "Tanto faz: o cache ignora a ordem"], 1, 30,
  "Assim, mudar o código não força reinstalar tudo."),
 ("Cache e boas práticas", "Por que juntar comandos com && em um único RUN?",
  ["Menos camadas e uma imagem menor", "Faz o container iniciar duas vezes", "É obrigatório no Docker", "Publica as portas automaticamente"], 1, 20,
  "Ex.: RUN apt-get update && apt-get install -y curl."),
 ("Cache e boas práticas", "Qual imagem base costuma gerar uma imagem final MENOR para um site?",
  ["nginx:alpine", "ubuntu:24.04 com nginx instalado via RUN", "As duas têm sempre o mesmo tamanho", "Depende só do tamanho do index.html"], 1, 30,
  "Imagens alpine e -slim são enxutas."),
 ("Cache e boas práticas", "Em FROM python:3.12-slim, o que o “-slim” indica?",
  ["Uma variante enxuta da imagem", "Uma versão beta do Python", "Uma imagem sem Python", "Uma imagem só para Windows"], 1, 20,
  "slim = variante menor, com menos pacotes."),
 ("Cache e boas práticas", "Por que não colocar uma senha em ENV no Dockerfile?",
  ["Ela fica gravada na imagem e quem tiver a imagem lê", "ENV não aceita números", "Deixa o build muito lento", "O container não consegue iniciar"], 1, 30,
  "Tudo que está no Dockerfile vira parte da imagem."),
 ("Cache e boas práticas", "Qual destes arquivos normalmente vai no .dockerignore?",
  ["O .env com senhas", "O index.html do site", "O app.py da aplicação", "O requirements.txt"], 1, 20,
  "Segredos, .git, logs e node_modules não devem entrar no contexto do build."),
 # ---------------- Imagem × volume ----------------
 ("Imagem × volume", "Qual é a regra de bolso imagem × volume?",
  ["A aplicação vai na imagem; o que ela produz, no volume", "Tudo vai no volume", "Tudo vai na imagem", "Dados na imagem; código no volume"], 1, 30,
  "Código e arquivos do site na imagem; banco, uploads e logs no volume."),
 ("Imagem × volume", "Você edita um arquivo de um bind mount. Quando o container vê a mudança?",
  ["Na hora, sem reconstruir nada", "Só depois de um docker build", "Só depois de recriar o container", "Nunca"], 1, 20,
  "Bind mount é a mesma pasta vista dos dois lados. Na imagem, só com novo build."),
]

# equilibra a posição da resposta correta (troca a correta com a da posição-alvo)
import random
_targets = ([1, 2, 3, 4] * 9)[:len(Q)]
random.Random(7).shuffle(_targets)
_Q = []
for (tema, q, ans, c, t, ex), tgt in zip(Q, _targets):
    ans = list(ans); ans[c-1], ans[tgt-1] = ans[tgt-1], ans[c-1]
    _Q.append((tema, q, ans, tgt, t, ex))
Q = _Q

ALLOWED_T = {5, 10, 20, 30, 60, 90, 120, 240}
FORBIDDEN = ["teamNN", "team01", "Operação Nexus", "docker-build-lab", "docker-volumes-lab", "docker-intro-lab", "Nexus", "equipe 01"]

# ---------------- validações
assert len(Q) >= 30, len(Q)
errs = []
for i, (tema, q, ans, c, t, ex) in enumerate(Q, 1):
    if len(q) > 120: errs.append(f"Q{i} pergunta {len(q)} > 120")
    for a in ans:
        if len(a) > 75: errs.append(f"Q{i} resposta {len(a)} > 75: {a}")
    if len(ans) != 4 or len(set(ans)) != 4: errs.append(f"Q{i} respostas inválidas")
    if c not in (1, 2, 3, 4): errs.append(f"Q{i} correta inválida")
    if t not in ALLOWED_T: errs.append(f"Q{i} tempo {t}")
    for f in FORBIDDEN:
        if f.lower() in (q + " ".join(ans)).lower(): errs.append(f"Q{i} termo proibido {f}")
assert not errs, "\n".join(errs)
temas = collections.Counter(x[0] for x in Q)
pos = collections.Counter(x[3] for x in Q)
print("questões:", len(Q), dict(temas), "posição correta:", dict(sorted(pos.items())))

# ---------------- xlsx no layout do modelo do Kahoot
wb = Workbook(); ws = wb.active; ws.title = "Sheet1"
ws["B2"] = "Quiz template"
ws["B2"].font = Font(bold=True, size=14)
ws["B3"] = "Add questions, at least two answer alternatives, time limit and choose correct answers (at least one). Have fun creating your awesome quiz!"
ws["B4"] = "Remember: questions have a limit of 120 characters and answers can have 75 characters max. Text will turn red in Excel or Google Docs if you exceed this limit. If several answers are correct, separate them with a comma."
ws["B5"] = "See an example question below (don't forget to overwrite this with your first question!)"
ws["B6"] = "And remember,  if you're not using Excel you need to export to .xlsx format before you upload to Kahoot!"
hdr = ["", "Question - max 120 characters", "Answer 1 - max 75 characters", "Answer 2 - max 75 characters",
       "Answer 3 - max 75 characters", "Answer 4 - max 75 characters",
       "Time limit (sec) – 5, 10, 20, 30, 60, 90, 120, or 240 secs", "Correct answer(s) - choose at least one"]
for col, h in enumerate(hdr, 1):
    cell = ws.cell(row=8, column=col, value=h or None)
    cell.font = Font(bold=True, color="FFFFFF")
    cell.fill = PatternFill("solid", fgColor="46178F")
    cell.alignment = Alignment(wrap_text=True, vertical="center")
for i, (tema, q, ans, c, t, ex) in enumerate(Q, 1):
    r = 8 + i
    ws.cell(row=r, column=1, value=i)
    ws.cell(row=r, column=2, value=q)
    for k, a in enumerate(ans):
        ws.cell(row=r, column=3 + k, value=a)
    ws.cell(row=r, column=7, value=t)
    ws.cell(row=r, column=8, value=c)
    for col in range(2, 7):
        ws.cell(row=r, column=col).alignment = Alignment(wrap_text=True, vertical="top")
for col, w in zip("ABCDEFGH", [5, 60, 34, 34, 34, 34, 16, 16]):
    ws.column_dimensions[col].width = w
ws.row_dimensions[8].height = 45
OUT.mkdir(parents=True, exist_ok=True)
wb.save(OUT / "Quiz_Kahoot_Dockerfile_2.xlsx")

# ---------------- gabarito comentado
L = ["# Quiz Kahoot 2: Dockerfile na prática — Gabarito comentado", "",
     "Uso do professor. Para comentar as respostas depois de cada pergunta (ou ao final).", "",
     f"**{len(Q)} questões**: " + ", ".join(f"{k}: {v}" for k, v in temas.items()) + ".", "",
     "| # | Tema | Pergunta | Resposta correta | Tempo |", "|---|---|---|---|---|"]
for i, (tema, q, ans, c, t, ex) in enumerate(Q, 1):
    L.append(f"| {i} | {tema} | {q.replace('|', '/')} | **{c}) {ans[c-1]}** | {t}s |")
L += ["", "## Explicações", ""]
for i, (tema, q, ans, c, t, ex) in enumerate(Q, 1):
    L.append(f"**{i}. {q}**  \nResposta: {c}) {ans[c-1]}. {ex}\n")
L += ["## Como importar no Kahoot", "",
      "1. Em kahoot.com, crie um novo kahoot (**Create → Kahoot**).",
      "2. Escolha a opção de criar/importar a partir de um arquivo (PDF).",
      f"3. Envie o arquivo `Quiz_Kahoot_Dockerfile_2.pdf` (ou, se preferir, a planilha `Quiz_Kahoot_Dockerfile_2.xlsx`) e confira na pré-visualização se as {len(Q)} perguntas e as respostas corretas vieram iguais ao documento.",
      "4. Revise o título, a imagem de capa e salve.", ""]
(OUT / "Quiz_Kahoot_2_Gabarito.md").write_text("\n".join(L), encoding="utf-8")
print("ok")

# ---------------- PDF (importação por arquivo no Kahoot): texto simples e estruturado
import html as _h
LET = "ABCD"
blocks = []
for i, (tema, q, ans, c, t, ex) in enumerate(Q, 1):
    opts = "".join(f"<li><b>{LET[k]})</b> {_h.escape(a)}</li>" for k, a in enumerate(ans))
    blocks.append(f"""<section class="q"><h2>Pergunta {i}</h2>
<p class="qt">{_h.escape(q)}</p><ul>{opts}</ul>
<p class="ok">Resposta correta: {LET[c-1]}) {_h.escape(ans[c-1])}</p>
<p class="meta">Tempo: {t} segundos</p></section>""")
doc = f"""<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><title>Quiz Kahoot 2 - Dockerfile</title>
<style>
@page {{ size: A4; margin: 18mm 18mm; }}
body {{ font-family: Inter, sans-serif; color:#111; font-size:12pt; }}
h1 {{ font-size:20pt; margin:0 0 4pt; }} .sub {{ color:#444; margin:0 0 14pt; }}
.q {{ break-inside: avoid; border-top:1px solid #ccc; padding:8pt 0 6pt; }}
h2 {{ font-size:12pt; margin:0 0 3pt; color:#46178f; }}
.qt {{ font-weight:700; margin:0 0 4pt; }}
ul {{ list-style:none; margin:0 0 4pt; padding:0; }} li {{ margin:1.5pt 0; }}
.ok {{ margin:2pt 0 0; color:#14532d; font-weight:600; }} .meta {{ margin:1pt 0 0; color:#555; font-size:10pt; }}
</style></head><body>
<h1>Quiz 2: Dockerfile na prática</h1>
<p class="sub">{len(Q)} perguntas de múltipla escolha, 4 alternativas cada, uma correta.</p>
{''.join(blocks)}</body></html>"""
(OUT / "Quiz_Kahoot_Dockerfile_2.html").write_text(doc, encoding="utf-8")
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page()
    pg.goto((OUT / "Quiz_Kahoot_Dockerfile_2.html").resolve().as_uri())
    pg.pdf(path=str(OUT / "Quiz_Kahoot_Dockerfile_2.pdf"), format="A4", print_background=True)
    b.close()
(OUT / "Quiz_Kahoot_Dockerfile_2.html").unlink()
print("pdf ok")
