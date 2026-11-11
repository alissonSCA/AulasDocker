#!/usr/bin/env python3
"""Gera o quiz no formato de importação de planilha do Kahoot + gabarito comentado.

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
 # ---------------- Dockerfile (foco da aula) ----------------
 ("Dockerfile", "O que é um Dockerfile?",
  ["Um arquivo de texto com a receita para construir uma imagem", "Um container já em execução",
   "Um volume gerenciado pelo Docker", "O programa que instala o Docker"], 1, 20,
  "É só texto: instruções lidas de cima para baixo pelo docker build."),
 ("Dockerfile", "Qual é o nome padrão do arquivo que o docker build procura na pasta?",
  ["dockerfile.txt", "Docker.yml", "Dockerfile", "build.sh"], 3, 20,
  "Exatamente “Dockerfile”, com D maiúsculo e sem extensão."),
 ("Dockerfile", "Qual instrução define a imagem base e normalmente é a primeira do Dockerfile?",
  ["RUN", "BASE", "COPY", "FROM"], 4, 20,
  "FROM escolhe o ponto de partida (ex.: nginx:alpine)."),
 ("Dockerfile", "Em FROM nginx:alpine, o que é “alpine”?",
  ["O nome do container", "A tag (versão/variante) da imagem", "A porta do servidor", "O nome do volume"], 2, 20,
  "nome:tag. A tag indica a versão/variante da imagem."),
 ("Dockerfile", "Se você não informar a tag (ex.: FROM nginx), qual tag o Docker usa?",
  ["latest", "v1", "stable", "Dá erro: a tag é obrigatória"], 1, 20,
  "Sem tag, vale :latest, que pode mudar sem aviso. Por isso é melhor fixar a tag."),
 ("Dockerfile", "Quando a instrução RUN é executada?",
  ["Toda vez que o container inicia", "Uma vez, durante o docker build", "Só no docker rm", "Quando alguém acessa o site"], 2, 20,
  "RUN roda no build e o resultado vira uma camada da imagem."),
 ("Dockerfile", "Quando a instrução CMD é executada?",
  ["Durante o docker build", "Só quando a imagem é baixada", "Toda vez que um container dessa imagem inicia", "Nunca: é só comentário"], 3, 20,
  "CMD é o comando padrão do container, executado a cada início."),
 ("Dockerfile", "Qual instrução leva o index.html do seu computador para dentro da imagem?",
  ["COPY", "EXPOSE", "WORKDIR", "ENV"], 1, 20,
  "COPY origem(host) destino(imagem)."),
 ("Dockerfile", "COPY e ADD parecem iguais. Qual é a recomendação na prática?",
  ["Usar sempre ADD", "Preferir COPY; ADD só se precisar baixar URL ou extrair .tar",
   "Os dois são proibidos em imagens nginx", "Usar os dois na mesma linha"], 2, 30,
  "ADD tem funções extras (URL, .tar). COPY é mais simples e previsível."),
 ("Dockerfile", "O que a instrução EXPOSE 80 faz?",
  ["Publica a porta 80 no host automaticamente", "Abre o firewall da máquina",
   "Documenta que a imagem escuta na porta 80", "Troca a porta do SSH para 80"], 3, 20,
  "EXPOSE só documenta. Quem publica de verdade é o -p no docker run."),
 ("Dockerfile", "Para que serve WORKDIR /app?",
  ["Apagar a pasta /app", "Definir /app como pasta de trabalho das instruções seguintes",
   "Criar um volume chamado app", "Copiar tudo para o host"], 2, 20,
  "Funciona como um cd permanente (e cria a pasta se não existir)."),
 ("Dockerfile", "ENV SAUDACAO=\"Olá\" faz o quê?",
  ["Cria uma variável de ambiente disponível nos containers", "Imprime Olá durante o build",
   "Define o nome da imagem", "Cria um usuário Linux"], 1, 20,
  "A variável fica disponível no build e em todo container da imagem."),
 ("Dockerfile", "Em docker build -t meu-site:v1 . o que significa o ponto final?",
  ["Fim do comando, é opcional", "A versão da imagem",
   "O contexto: a pasta com o Dockerfile e os arquivos", "Rodar em segundo plano"], 3, 30,
  "O “.” é o contexto do build. Sem ele: “requires exactly 1 argument”."),
 ("Dockerfile", "No docker build, para que serve a opção -t?",
  ["Dar nome e tag à imagem", "Rodar o build em modo texto", "Testar a imagem", "Definir o tempo limite"], 1, 20,
  "-t nome:tag, por exemplo -t meu-site:v1."),
 ("Dockerfile", "Qual comando lista as imagens que existem na sua máquina?",
  ["docker ps", "docker images", "docker volume ls", "docker list"], 2, 20,
  "docker images (ou docker image ls). docker ps lista containers."),
 ("Dockerfile", "Você editou o index.html DEPOIS do build. O site no container já rodando muda?",
  ["Sim, na hora", "Sim, mas só depois de 1 minuto",
   "Não: é preciso reconstruir a imagem e recriar o container", "Não: o arquivo é apagado"], 3, 30,
  "O COPY tirou uma cópia no build. A imagem é somente leitura."),
 ("Dockerfile", "Cada instrução como RUN ou COPY no Dockerfile gera o quê na imagem?",
  ["Um container novo", "Uma nova camada", "Um volume novo", "Uma nova porta"], 2, 20,
  "Imagens são pilhas de camadas, e o Docker guarda cada uma em cache."),
 ("Dockerfile", "No cache de build, se a linha do COPY mudou, o que é refeito?",
  ["Só o FROM", "Nada: o cache resolve", "Aquela linha e todas as abaixo dela", "Todas as linhas, sempre"], 3, 30,
  "Linhas antes da mudança vêm do cache (CACHED). Dali para baixo, tudo é refeito."),
 ("Dockerfile", "Boa prática de ordem no Dockerfile:",
  ["Seu código primeiro, pacotes por último", "O que muda pouco em cima, o que muda muito embaixo",
   "A ordem não faz diferença", "Um FROM por linha"], 2, 30,
  "Assim, editar o código não força reinstalar os pacotes."),
 ("Dockerfile", "Por que usar -y em RUN apt-get install -y curl?",
  ["Deixa a instalação mais rápida", "Instala a versão mais nova",
   "Ninguém está lá para responder “Y” durante o build", "Sem -y o pacote vai pro host"], 3, 30,
  "Sem -y o apt espera confirmação e o build falha."),
 ("Dockerfile", "Para que serve o arquivo .dockerignore?",
  ["Listar o que NÃO deve ir para o contexto do build", "Ignorar erros do build",
   "Listar containers que não devem iniciar", "Esconder a imagem do docker images"], 1, 20,
  "Parecido com o .gitignore: deixa o build mais leve e evita vazar arquivos (.env, .git)."),
 # ---------------- Volumes (aula anterior) ----------------
 ("Volumes", "O que acontece com os dados da camada gravável quando o container é removido (docker rm)?",
  ["Vão para o Docker Hub", "São removidos junto com o container", "Viram uma nova imagem", "Ficam salvos no volume"], 2, 20,
  "A camada gravável é do container e some com ele."),
 ("Volumes", "No bind mount -v ~/site:/usr/share/nginx/html, quem escolhe a pasta no host?",
  ["Você, que informa o caminho", "O Docker, automaticamente", "O nginx", "O Docker Hub"], 1, 20,
  "Bind mount: você aponta um caminho do host."),
 ("Volumes", "Qual comando cria um named volume chamado dados?",
  ["docker volume create dados", "docker run dados", "mkdir dados", "docker build dados"], 1, 20,
  "docker volume create dados. Depois: -v dados:/caminho."),
 ("Volumes", "O site precisa guardar os uploads dos usuários. Onde guardar?",
  ["Na imagem, via COPY", "Na camada gravável do container", "Num volume", "No Dockerfile"], 3, 30,
  "O que a aplicação produz (dados) vai em volume. O que é a aplicação vai na imagem."),
 # ---------------- Docker básico ----------------
 ("Docker básico", "Em docker run -p 8080:80, o que é o 8080?",
  ["A porta dentro do container", "A porta no host (sua máquina)", "O número do processo", "O tamanho da imagem"], 2, 20,
  "-p host:container."),
 ("Docker básico", "Qual flag do docker run deixa o container rodando em segundo plano?",
  ["-p", "-v", "-d", "-t"], 3, 20,
  "-d = detached."),
 ("Docker básico", "Qual comando mostra os containers em execução?",
  ["docker images", "docker ps", "docker build", "docker history"], 2, 20,
  "docker ps (com -a mostra também os parados)."),
 # ---------------- Linux / SSH / fundamentos ----------------
 ("Linux/SSH", "No comando ssh aluno@192.168.0.10 -p 2201, o que é o 2201?",
  ["A senha", "O usuário", "A porta", "O IP"], 3, 20,
  "-p define a porta do SSH."),
 ("Linux/SSH", "“permission denied” ao rodar docker ps sem sudo. Qual a causa mais provável?",
  ["O Docker não está instalado", "O usuário não está no grupo docker", "O container foi apagado", "Falta o Dockerfile"], 2, 30,
  "Sem estar no grupo docker, só com sudo dá para falar com o daemon."),
]

# equilibra a posição da resposta correta (troca a correta com a da posição-alvo)
import random
_targets = ([1, 2, 3, 4] * 8)[:len(Q)]
random.Random(7).shuffle(_targets)
_Q = []
for (tema, q, ans, c, t, ex), tgt in zip(Q, _targets):
    ans = list(ans); ans[c-1], ans[tgt-1] = ans[tgt-1], ans[c-1]
    _Q.append((tema, q, ans, tgt, t, ex))
Q = _Q

ALLOWED_T = {5, 10, 20, 30, 60, 90, 120, 240}
FORBIDDEN = ["teamNN", "team01", "Operação Nexus", "docker-build-lab", "docker-volumes-lab", "docker-intro-lab"]

# ---------------- validações
assert 28 <= len(Q) <= 32, len(Q)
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
wb.save(OUT / "Quiz_Kahoot_Dockerfile.xlsx")

# ---------------- gabarito comentado
L = ["# Quiz Kahoot: Dockerfile + revisão — Gabarito comentado", "",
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
      "3. Envie o arquivo `Quiz_Kahoot_Dockerfile.pdf` (ou, se preferir, a planilha `Quiz_Kahoot_Dockerfile.xlsx`) e confira na pré-visualização se as 30 perguntas e as respostas corretas vieram iguais ao documento.",
      "4. Revise o título, a imagem de capa e salve.", ""]
(OUT / "Quiz_Kahoot_Gabarito.md").write_text("\n".join(L), encoding="utf-8")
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
doc = f"""<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><title>Quiz Kahoot - Dockerfile</title>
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
<h1>Quiz: Dockerfile e revisão de Docker</h1>
<p class="sub">{len(Q)} perguntas de múltipla escolha, 4 alternativas cada, uma correta.</p>
{''.join(blocks)}</body></html>"""
(OUT / "Quiz_Kahoot_Dockerfile.html").write_text(doc, encoding="utf-8")
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page()
    pg.goto((OUT / "Quiz_Kahoot_Dockerfile.html").resolve().as_uri())
    pg.pdf(path=str(OUT / "Quiz_Kahoot_Dockerfile.pdf"), format="A4", print_background=True)
    b.close()
(OUT / "Quiz_Kahoot_Dockerfile.html").unlink()
print("pdf ok")
