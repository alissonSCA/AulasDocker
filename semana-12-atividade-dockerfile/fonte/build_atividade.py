#!/usr/bin/env python3
"""Gera Atividade_Dockerfile.pdf (folha do aluno) e Atividade_Dockerfile_Gabarito.md.

Uso: python3 build_atividade.py <pasta_de_saida>
HTML -> PDF via Playwright (Chromium), A4.
"""
import sys, pathlib, html

OUT = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".")
OUT.mkdir(parents=True, exist_ok=True)
e = html.escape

FORBIDDEN = ["teamNN", "team01", "Operação Nexus", "docker-build-lab", "docker-volumes-lab",
             "docker-intro-lab", "Nexus", "sabotagem", "equipe 01"]

# ---------------------------------------------------------------- conteúdo
# Parte 1: associação (instrução, letra correta); coluna da direita em ordem fixa
P1_LEFT = ["FROM", "RUN", "COPY", "ADD", "WORKDIR", "ENV", "EXPOSE", "CMD", "ENTRYPOINT", "# (no início da linha)"]
P1_RIGHT = [  # letra, descrição, instrução correspondente
    ("A", "Define a pasta de trabalho das instruções seguintes (e cria a pasta se ela não existir).", "WORKDIR"),
    ("B", "Comando padrão executado toda vez que um container da imagem inicia.", "CMD"),
    ("C", "Escolhe a imagem base, o ponto de partida da nova imagem.", "FROM"),
    ("D", "Marca um comentário: a linha é ignorada pelo Docker.", "# (no início da linha)"),
    ("E", "Copia arquivos da pasta do contexto do build para dentro da imagem.", "COPY"),
    ("F", "Comando fixo do container, que não é trocado quando se passa outro comando no docker run.", "ENTRYPOINT"),
    ("G", "Cria uma variável de ambiente disponível no build e nos containers.", "ENV"),
    ("H", "Executa um comando durante o build e grava o resultado como nova camada.", "RUN"),
    ("I", "Documenta em qual porta a aplicação da imagem escuta.", "EXPOSE"),
    ("J", "Copia como o COPY e, além disso, descompacta arquivos .tar e baixa URLs.", "ADD"),
]
P1_ANS = {instr: letra for letra, _, instr in P1_RIGHT}

P2 = [  # item, resposta (B = build, R = run/início)
    ("RUN apt-get install -y curl", "B"),
    ('CMD ["python", "app.py"]', "R"),
    ("COPY index.html /usr/share/nginx/html/", "B"),
    ("Baixar a imagem base do FROM (quando ela ainda não está na máquina)", "B"),
    ("Publicar a porta com -p 8080:80", "R"),
    ('ENTRYPOINT ["nginx"]', "R"),
]

P5_TRUE_FALSE = [
    ("A instrução EXPOSE 80 já publica a porta 80 no computador hospedeiro (host).", "F",
     "EXPOSE só documenta. Quem publica é o -p no docker run."),
    ("A instrução RUN é executada toda vez que o container inicia.", "F",
     "RUN roda uma vez, no build. Quem roda a cada início é o CMD/ENTRYPOINT."),
    ("Se o Dockerfile tiver dois CMD, só o último vale.", "V", "Apenas o último CMD do arquivo tem efeito."),
    ("Editar o index.html no host depois do build muda o site do container que já está rodando.", "F",
     "O COPY tirou uma cópia no build; é preciso reconstruir a imagem e recriar o container."),
    ("Por padrão, o docker build procura um arquivo chamado exatamente Dockerfile, sem extensão.", "V",
     "D maiúsculo, sem .txt."),
    ("Se a tag não for informada (ex.: FROM nginx), o Docker usa a tag latest.", "V",
     "latest pode mudar sem aviso; prefira tags explícitas."),
    ("O arquivo .dockerignore serve para o Docker ignorar erros durante o build.", "F",
     "Ele lista o que NÃO entra no contexto do build (.git, .env, logs...)."),
    ("Uma mesma imagem pode dar origem a vários containers ao mesmo tempo.", "V",
     "Uma receita, muitos pratos: cada container ganha sua própria camada gravável."),
]

P6 = [  # item, resposta (I = imagem, V = volume)
    ("O index.html e o style.css do site", "I"),
    ("Os arquivos do banco de dados da loja", "V"),
    ("As fotos que os usuários enviam (uploads)", "V"),
    ("A biblioteca flask, instalada com pip install", "I"),
    ("Os arquivos de log que a aplicação vai gerando", "V"),
    ("O código-fonte app.py", "I"),
]

# ---------------------------------------------------------------- HTML
def code(s):
    return f'<pre class="code">{e(s)}</pre>'

def lines(n):
    return '<div class="lines">' + '<div class="ln"></div>' * n + '</div>'

parts = []

parts.append(f"""
<section>
<h2>Parte 1 — Cada instrução no seu lugar</h2>
<p class="inst">Escreva, ao lado de cada instrução, a letra da descrição correspondente. Cada letra é usada uma única vez.</p>
<table class="assoc"><tbody>
{''.join(f'<tr><td class="l"><code>{e(l)}</code></td><td class="blank">(____)</td><td class="r"><b>{r[0]}.</b> {e(r[1])}</td></tr>' for l, r in zip(P1_LEFT, P1_RIGHT))}
</tbody></table>
</section>""")

parts.append(f"""
<section>
<h2>Parte 2 — Build ou execução?</h2>
<p class="inst">Marque <b>B</b> se acontece durante o <code>docker build</code> ou <b>R</b> se acontece no <code>docker run</code> / quando o container inicia.</p>
<table class="tf"><tbody>
{''.join(f'<tr><td class="blank">(____)</td><td>{i}. <code>{e(t)}</code></td></tr>' if t.split()[0].isupper() else f'<tr><td class="blank">(____)</td><td>{i}. {e(t)}</td></tr>' for i, (t, _) in enumerate(P2, 1))}
</tbody></table>
</section>""")

parts.append(f"""
<section>
<h2>Parte 3 — Complete as lacunas</h2>
<p class="inst"><b>a)</b> Complete o Dockerfile de uma aplicação Python que imprime a variável SAUDACAO.</p>
<pre class="code">________ python:3.12-slim
________ /app
________ SAUDACAO="Olá, turma!"
________ app.py .
________ ["python", "app.py"]</pre>
<p class="inst"><b>b)</b> Complete o comando que constrói a imagem com o nome <code>saudacao</code> e a tag <code>v1</code>, usando a pasta atual:</p>
<pre class="code">docker ________ ____ saudacao:v1 ____</pre>
<p class="inst"><b>c)</b> Complete o comando que roda essa imagem em segundo plano, com o nome <code>meuapp</code>, ligando a porta 8080 do host à porta 80 do container:</p>
<pre class="code">docker run ____ ____ meuapp ____ 8080:80 saudacao:v1</pre>
</section>""")

p4_df = """FROM ubuntu
RUN apt-get update
RUN apt-get install nginx
ENV SENHA_ADMIN="admin123"
COPY index.html /var/www/html/
# publica o site na porta 8080 do host
EXPOSE 8080
CMD ["nginx", "-g", "daemon off;"]"""
p4_numbered = "\n".join(f"{i:>2}  {l}" for i, l in enumerate(p4_df.splitlines(), 1))
parts.append(f"""
<section>
<h2>Parte 4 — Caça aos erros</h2>
<p class="inst">Um colega salvou o arquivo abaixo com o nome <code>dockerfile.txt</code> e, na mesma pasta, rodou
<code>docker build -t site</code>. Encontre <b>pelo menos 5 problemas</b> (no arquivo, no nome dele ou no comando) e diga como corrigir cada um.</p>
{code(p4_numbered)}
<table class="grid"><thead><tr><th style="width:16%">Linha / onde</th><th style="width:42%">Problema</th><th>Correção</th></tr></thead>
<tbody>{'<tr><td></td><td></td><td></td></tr>' * 6}</tbody></table>
</section>""")

p5_df = """1  FROM python:3.12-slim
2  WORKDIR /app
3  COPY . .
4  RUN pip install flask
5  CMD ["python", "app.py"]"""
parts.append(f"""
<section class="pb">
<h2>Parte 5 — Cache e ordem das instruções</h2>
<p class="inst">Observe o Dockerfile abaixo (à esquerda). A imagem já foi construída uma vez.</p>
<div style="display:flex;gap:10pt;align-items:stretch;break-inside:avoid">
<div style="flex:1">{code(p5_df)}</div>
<div style="flex:1;display:flex;flex-direction:column"><p class="q" style="margin-top:2pt"><b>b)</b> Reescreva-o em uma ordem que aproveite melhor o cache:</p><div class="box" style="flex:1;min-height:22mm"></div></div>
</div>
<p class="q"><b>a)</b> A equipe alterou <b>só</b> o arquivo <code>app.py</code> e rodou o <code>docker build</code> de novo. Quais linhas vêm do cache (CACHED) e quais são refeitas?</p>
{lines(2)}
<p class="q"><b>c)</b> Com a sua nova ordem, se só o <code>app.py</code> mudar, quais linhas serão refeitas? Por que isso deixa o build mais rápido?</p>
{lines(2)}
</section>""")

parts.append(f"""
<section>
<h2>Parte 6 — Imagem ou volume?</h2>
<p class="inst">Pense numa loja virtual em container. Marque <b>I</b> se o item deve ir <b>na imagem</b> (pelo Dockerfile) ou <b>V</b> se deve ficar <b>num volume</b>.</p>
<table class="tf"><tbody>
{''.join(f'<tr><td class="blank">(____)</td><td>{i}. {e(P6[i-1][0])}</td><td class="blank">(____)</td><td>{i+3}. {e(P6[i+2][0])}</td></tr>' for i in range(1, 4))}
</tbody></table>
</section>""")

parts.append(f"""
<section>
<h2>Parte 7 — Verdadeiro ou falso</h2>
<p class="inst">Marque (V) para verdadeiro ou (F) para falso.</p>
<table class="tf"><tbody>
{''.join(f'<tr><td class="blank">(____)</td><td>{i}. {e(t)}</td></tr>' for i, (t, _, _) in enumerate(P5_TRUE_FALSE, 1))}
</tbody></table>
</section>""")

p8_tree = """portal/
├── Dockerfile      ← você vai escrever
└── site/
    ├── index.html
    ├── style.css
    └── logo.png"""
parts.append(f"""
<section>
<h2>Parte 8 — Agora é com você</h2>
<p class="inst">Você está dentro da pasta <code>portal</code>, organizada assim:</p>
{code(p8_tree)}
<p class="q"><b>a)</b> Escreva um Dockerfile que use a imagem <code>nginx:alpine</code>, copie <b>todo o conteúdo</b> da pasta <code>site/</code> para <code>/usr/share/nginx/html/</code> e documente que a imagem escuta na porta 80.</p>
<div class="box" style="height:28mm;break-inside:avoid"></div>
<p class="q"><b>b)</b> Escreva o comando que constrói a imagem com o nome <code>portal</code> e a tag <code>v1</code>.</p>
{lines(1)}
<p class="q"><b>c)</b> Escreva o comando que roda a imagem em segundo plano, com o nome <code>portal</code>, acessível pela porta 8080 do host.</p>
{lines(1)}
<p class="q"><b>d)</b> Você mudou o <code>style.css</code>. Quais comandos, em ordem, colocam a versão <code>v2</code> no ar no lugar da <code>v1</code>?</p>
{lines(3)}
</section>""")

parts.append(f"""
<section>
<h2>Parte 9 — Explique com suas palavras</h2>
<p class="q"><b>1.</b> Qual a diferença entre <code>RUN</code> e <code>CMD</code>? Dê um exemplo de uso de cada um.</p>
{lines(3)}
<p class="q"><b>2.</b> A regra de bolso diz: “o que é a aplicação vai na imagem; o que a aplicação produz vai no volume”.
Explique essa regra usando o exemplo de uma loja virtual. O que aconteceria se os pedidos dos clientes ficassem só na camada gravável do container?</p>
{lines(4)}
</section>""")

doc = f"""<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><title>Atividade — Dockerfile</title>
<style>
@page {{ size: A4; margin: 14mm 15mm 16mm; }}
* {{ box-sizing: border-box; }}
body {{ font-family: Inter, 'DejaVu Sans', sans-serif; color:#16202a; font-size:10.5pt; line-height:1.38; margin:0; }}
code, pre {{ font-family: 'DejaVu Sans Mono', monospace; font-size:9.4pt; }}
code {{ background:#eef2f6; padding:0 3px; border-radius:3px; }}
header {{ border-bottom:3px solid #1B3A4B; padding-bottom:6pt; margin-bottom:8pt; }}
.kicker {{ color:#2E6F8E; font-weight:700; letter-spacing:.12em; font-size:8.5pt; text-transform:uppercase; }}
h1 {{ font-size:19pt; margin:2pt 0 2pt; color:#1B3A4B; }}
.sub {{ margin:0; color:#425466; font-size:9.5pt; }}
.idrow {{ display:flex; gap:10pt; margin:8pt 0 4pt; font-size:10pt; }}
.idrow span {{ flex:1; border-bottom:1px solid #8796a5; padding-bottom:2pt; }}
.idrow span.s {{ flex:0 0 22%; }}
.note {{ background:#fff6e5; border-left:4px solid #F2A93B; padding:5pt 8pt; font-size:9.3pt; margin:6pt 0 4pt; }}
section {{ margin-top:9pt; }}
section.pb {{ break-before:page; margin-top:0; }}
section {{ break-inside:auto; }}
h2 {{ font-size:12pt; color:#fff; background:#1B3A4B; padding:3pt 8pt; border-radius:3px; margin:0 0 5pt; break-after:avoid; }}
.inst {{ margin:3pt 0 5pt; }}
.q {{ margin:7pt 0 3pt; break-after:avoid; }}
pre.code {{ background:#0f1e29; color:#e7eef4; padding:7pt 10pt; border-radius:5px; margin:4pt 0 6pt; white-space:pre; break-inside:avoid; line-height:1.45; }}
table {{ border-collapse:collapse; width:100%; }}
table.assoc td {{ padding:3pt 4pt; vertical-align:top; border-bottom:1px solid #e3e8ee; }}
table.assoc td.l {{ width:24%; white-space:nowrap; }}
td.blank {{ width:52pt; white-space:nowrap; color:#425466; }}
table.tf td {{ padding:3.5pt 4pt; vertical-align:top; border-bottom:1px solid #e3e8ee; }}
table.grid th, table.grid td {{ border:1px solid #9aa8b6; padding:3pt 5pt; text-align:left; }}
table.grid th {{ background:#e8eef3; font-size:9.5pt; }}
table.grid td {{ height:9.5mm; }}
tr {{ break-inside:avoid; }}
.lines .ln {{ border-bottom:1px solid #b4bfca; height:6.6mm; }}
.box {{ border:1px solid #9aa8b6; border-radius:4px; }}
</style></head><body>
<header>
<div class="kicker">Docker e Administração de Sistemas Linux · Curso Técnico em Informática</div>
<h1>Atividade — Dockerfile</h1>
<p class="sub">Da receita à imagem: instruções, build, cache e imagem × volume</p>
<div class="idrow"><span>Nome:</span><span class="s">Turma:</span><span class="s">Data: ___/___/_____</span></div>
</header>
<div class="note">Resolva sem consultar o material sempre que possível. Nos comandos, considere que o seu usuário já pode usar o <code>docker</code> sem <code>sudo</code>.</div>
{''.join(parts)}
</body></html>"""

# checagem de termos proibidos no HTML
low = doc.lower()
bad = [f for f in FORBIDDEN if f.lower() in low]
assert not bad, f"termos proibidos: {bad}"

html_path = OUT / "_atividade.html"
html_path.write_text(doc, encoding="utf-8")
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page()
    pg.goto(html_path.resolve().as_uri())
    pg.pdf(path=str(OUT / "Atividade_Dockerfile.pdf"), format="A4", print_background=True,
           display_header_footer=True, header_template="<span></span>",
           footer_template='<div style="font-size:8pt;color:#6b7a89;width:100%;text-align:center;font-family:sans-serif">'
                           'Atividade — Dockerfile · página <span class="pageNumber"></span> de <span class="totalPages"></span></div>')
    b.close()
html_path.unlink()

# ---------------------------------------------------------------- gabarito
G = ["# Atividade — Dockerfile: gabarito comentado", "",
     "Uso exclusivo do professor. Tempo sugerido: 50 a 60 minutos (individual ou em dupla).", "",
     "## Parte 1 — Cada instrução no seu lugar", "",
     "| Instrução | Letra |", "|---|---|"]
for l in P1_LEFT:
    G.append(f"| `{l}` | **{P1_ANS[l]}** |")
G += ["", "Sequência na ordem da folha: " + ", ".join(P1_ANS[l] for l in P1_LEFT) + ".", "",
      "## Parte 2 — Build ou execução?", ""]
expl2 = ["RUN roda no build e vira camada.", "CMD roda a cada início do container.",
         "COPY copia no build; o arquivo fica congelado na imagem.",
         "O FROM baixa a base durante o build, se ela não estiver na máquina.",
         "-p é opção do docker run; nada a ver com o build.",
         "ENTRYPOINT, como o CMD, é o que roda quando o container inicia."]
for i, ((t, a), ex) in enumerate(zip(P2, expl2), 1):
    G.append(f"{i}. **{a}** — `{t}`. {ex}")
G += ["", "## Parte 3 — Complete as lacunas", "",
      "a)", "```dockerfile", "FROM python:3.12-slim", "WORKDIR /app", 'ENV SAUDACAO="Olá, turma!"',
      "COPY app.py .", 'CMD ["python", "app.py"]', "```",
      "b) `docker build -t saudacao:v1 .` (o ponto é o contexto: a pasta atual).", "",
      "c) `docker run -d --name meuapp -p 8080:80 saudacao:v1` (aceite `-d`, `--name meuapp` e `-p` em qualquer ordem, desde que `--name` venha seguido do nome e `-p` seguido de `8080:80`).", "",
      "## Parte 4 — Caça aos erros", "",
      "Aceite quaisquer 5 entre os 7 abaixo:", "",
      "| Onde | Problema | Correção |", "|---|---|---|",
      "| Nome do arquivo | `dockerfile.txt` não é encontrado pelo `docker build` | Renomear para `Dockerfile` (D maiúsculo, sem extensão) |",
      "| Comando | Falta o ponto (contexto): erro “requires exactly 1 argument” | `docker build -t site:v1 .` |",
      "| Linha 1 | `FROM ubuntu` sem tag usa `latest`, que pode mudar sem aviso | Fixar a tag, ex.: `FROM ubuntu:24.04` (ou usar `nginx:alpine`, já pronta e menor) |",
      "| Linha 3 | `apt-get install` sem `-y` espera confirmação e o build falha | `apt-get install -y nginx` |",
      "| Linhas 2–3 | `update` e `install` em RUNs separados: mais camadas e risco de cache desatualizado do `update` | `RUN apt-get update && apt-get install -y nginx` |",
      "| Linha 4 | Senha no `ENV` fica gravada na imagem: qualquer um com a imagem consegue ler | Não colocar segredos no Dockerfile; passar na hora de rodar ou usar um gerenciador de segredos |",
      "| Linhas 6–7 | `EXPOSE` não publica porta nenhuma; além disso o nginx escuta na 80, não na 8080 | `EXPOSE 80` e publicar no run com `-p 8080:80` |",
      "", "Também vale aceitar o comando sem tag (`-t site` vira `site:latest`) como observação de boa prática.", "",
      "## Parte 5 — Cache e ordem", "",
      "a) Linhas 1 e 2 vêm do cache. A partir da linha 3 (`COPY . .`), que mudou porque o `app.py` mudou, tudo é refeito: 3, 4 e 5. Ou seja, o `pip install flask` roda de novo à toa.", "",
      "b)", "```dockerfile", "FROM python:3.12-slim", "WORKDIR /app", "RUN pip install flask", "COPY . .",
      'CMD ["python", "app.py"]', "```", "",
      "c) Só as linhas do `COPY` e do `CMD` (4 e 5). A instalação do flask, que é a parte demorada, vem do cache. Regra: o que muda pouco em cima, o que muda muito embaixo.", "",
      "## Parte 6 — Imagem ou volume?", ""]
for i, (t, a) in enumerate(P6, 1):
    G.append(f"{i}. **{a}** — {t}")
G += ["", "Regra de bolso: o que É a aplicação (código, arquivos estáticos, bibliotecas) vai na imagem; o que a aplicação PRODUZ (dados, uploads, logs) vai no volume.", "",
      "## Parte 7 — Verdadeiro ou falso", ""]
for i, (t, a, ex) in enumerate(P5_TRUE_FALSE, 1):
    G.append(f"{i}. **{a}** — {ex}")
G += ["", "## Parte 8 — Agora é com você", "",
      "a)", "```dockerfile", "FROM nginx:alpine", "COPY site/ /usr/share/nginx/html/", "EXPOSE 80", "```",
      "Aceitar também `COPY ./site/ /usr/share/nginx/html/`. Não aceitar `COPY . /usr/share/nginx/html/` sem comentário: copiaria o próprio Dockerfile e deixaria o site em `/usr/share/nginx/html/site/`.", "",
      "b) `docker build -t portal:v1 .`", "",
      "c) `docker run -d --name portal -p 8080:80 portal:v1`", "",
      "d)", "```bash", "docker build -t portal:v2 .", "docker rm -f portal          # (ou docker stop portal && docker rm portal)",
      "docker run -d --name portal -p 8080:80 portal:v2", "```",
      "Ponto-chave: sem reconstruir a imagem e recriar o container, o site continua mostrando o CSS antigo.", "",
      "## Parte 9 — Explique com suas palavras", "",
      "1. `RUN` roda **uma vez, durante o build**, e o resultado vira camada da imagem (ex.: `RUN apt-get install -y curl`). `CMD` define o comando que roda **toda vez que um container inicia** (ex.: `CMD [\"python\", \"app.py\"]`). Só o último CMD vale.", "",
      "2. Esperado: o código da loja, as páginas e as bibliotecas fazem parte da aplicação e devem ir na imagem (são iguais em toda cópia e mudam só numa nova versão). Pedidos, cadastros e fotos de produtos enviadas são dados produzidos pela aplicação e devem ir num volume. Se os pedidos ficassem só na camada gravável, seriam perdidos no `docker rm` (por exemplo, ao trocar o container pela versão nova da imagem).", ""]
(OUT / "Atividade_Dockerfile_Gabarito.md").write_text("\n".join(G), encoding="utf-8")
print("atividade ok")
