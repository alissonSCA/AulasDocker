#!/usr/bin/env python3
"""Gera Slides_Dockerfile.html e exporta para PDF (16:9) com Playwright/Chromium.

Visual alinhado ao deck "Desvendando Docker Volumes" usado na aula anterior:
fundo claro, kicker azul em caixa alta, títulos navy, pílula "Slide NN",
blocos de código escuros, capa e encerramento em navy.
"""
import html, re, sys, pathlib

OUT = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".")
TITLE = "Dockerfile — Construindo Suas Próprias Imagens"

# ------------------------------------------------------------------ helpers
INSTR = r"(FROM|RUN|COPY|ADD|WORKDIR|ENV|EXPOSE|CMD|ENTRYPOINT|VOLUME|USER|ARG|LABEL)"


def hl_line(line: str) -> str:
    raw = line
    # separa comentário de fim de linha (" # ...") — sem mexer em '#' dentro de aspas simples
    code, comment = raw, ""
    m = re.search(r"(^|\s)(#.*)$", raw)
    if m and raw.count('"', 0, m.start(2)) % 2 == 0:
        code, comment = raw[: m.start(2)], m.group(2)
    out = html.escape(code)
    out = re.sub(r"(&quot;.*?&quot;)", r'<span class="s">\1</span>', out)
    out = re.sub(r"^(\s*)" + INSTR + r"\b", r'\1<span class="k">\2</span>', out)
    out = re.sub(r"^(\$ )", r'<span class="p">\1</span>', out)
    out = re.sub(r'(<span class="p">\$ </span>)(sudo )?(docker|mkdir|cd|nano|curl|ls|cat|echo|ssh)\b',
                 r'\1<span class="d">\2\3</span>', out)
    out = re.sub(r"^(Step \d+/\d+|#\d+ |=&gt; |&gt;)", r'<span class="m">\1</span>', out)
    out = out.replace("CACHED", '<span class="ok">CACHED</span>')
    if comment:
        out += f'<span class="c">{html.escape(comment)}</span>'
    return out or "&nbsp;"


def code(text: str, title: str | None = None, cls: str = "") -> str:
    lines = text.strip("\n").split("\n")
    body = "\n".join(hl_line(l) for l in lines)
    bar = ""
    if title:
        bar = (f'<div class="bar"><i></i><i></i><i></i><span>{html.escape(title)}</span></div>')
    return f'<div class="code {cls}">{bar}<pre>{body}</pre></div>'


def slide(kicker, title, body, cls=""):
    return dict(kicker=kicker, title=title, body=body, cls=cls)


def cards(items, cols=3, cls=""):
    out = []
    for it in items:
        tone = it.get("tone", "")
        out.append(
            f'<div class="card {tone}"><div class="ct">{it["t"]}</div>'
            f'<div class="cd">{it["d"]}</div></div>')
    return f'<div class="grid g{cols} {cls}">' + "".join(out) + "</div>"


def bullets(items):
    return '<ul class="bl">' + "".join(f"<li>{i}</li>" for i in items) + "</ul>"


# ------------------------------------------------------------------ slides
S = []

S.append(dict(cover=True, body=f"""
<div class="eyebrow">Técnico em Informática · Docker &amp; Linux</div>
<h1>Dockerfile</h1>
<p class="sub">Construindo suas próprias imagens: da receita ao container rodando</p>
{code('''FROM nginx:alpine
COPY index.html /usr/share/nginx/html/
# a sua imagem, pronta para rodar em qualquer lugar''', cls="cover-code")}
"""))

S.append(slide("Visão geral", "Agenda da aula", f"""
<div class="agenda">
  <div><b>1.</b> Recapitulando<span>imagens, camadas e volumes</span></div>
  <div><b>5.</b> Construindo de verdade<span><code>docker build</code> no terminal</span></div>
  <div><b>2.</b> O problema<span>levar o site pronto, sem volume</span></div>
  <div><b>6.</b> Cache e camadas<span>por que a ordem importa</span></div>
  <div><b>3.</b> O que é um Dockerfile<span>receita → imagem → container</span></div>
  <div><b>7.</b> Imagem × volume<span>o que vai onde</span></div>
  <div><b>4.</b> As instruções<span>FROM, RUN, COPY, WORKDIR, ENV, EXPOSE, CMD</span></div>
  <div><b>8.</b> Prática + Kahoot<span>atividade e quiz no final</span></div>
</div>"""))

S.append(slide("De onde viemos", "O que já sabemos até aqui", cards([
    dict(t="Linux e SSH", d="<code>ssh usuario@ip -p porta</code>, e lá dentro: <code>ls</code>, <code>cd</code>, <code>cat</code>, <code>nano</code>."),
    dict(t="Rodar imagens prontas", d="<code>docker run -d -p 8080:80 --name site nginx</code> — a imagem vem do Docker Hub."),
    dict(t="Camadas", d="Uma imagem é uma pilha de camadas <b>somente leitura</b>; o container ganha uma camada gravável por cima."),
    dict(t="Camada gravável é efêmera", d="Tudo que o container escreve nela some no <code>docker rm</code>."),
    dict(t="Bind mount", d="<code>-v ~/site:/caminho</code> — você escolhe a pasta no host."),
    dict(t="Named volume", d="<code>-v dados:/caminho</code> — você dá um nome, o Docker cuida do lugar."),
], cols=3) + '<p class="foot-note">Hoje a pergunta muda: <b>e se a imagem pronta fosse a nossa?</b></p>'))

S.append(slide("O problema", "E se eu quiser levar o meu site pronto?", f"""
<p class="lead">Até agora o conteúdo do site vinha de fora: uma imagem genérica (<code>nginx</code>) + um volume com os nossos arquivos.
Funciona para editar ao vivo, mas sem aquela pasta o site não existe.</p>
<div class="two">
  <div><div class="lbl">Como fizemos até aqui</div>
  {code('''$ docker run -d -p 8080:80 \\
    -v ~/site:/usr/share/nginx/html nginx''')}
  <p class="cap">A imagem é genérica; o conteúdo depende de uma pasta externa.</p></div>
  <div><div class="lbl blue">Com um Dockerfile</div>
  {code('''FROM nginx:alpine
COPY index.html /usr/share/nginx/html/''')}
  <p class="cap">O conteúdo passa a fazer <b>parte da imagem</b>. Roda igual em qualquer máquina.</p></div>
</div>"""))

S.append(slide("Analogia", "Receita, prato pronto, prato servido", f"""
<div class="flow">
  <div class="fstep"><div class="ftag">Dockerfile</div><div class="fbig">📄 Receita</div><div class="fdesc">arquivo de texto com o passo a passo</div></div>
  <div class="arrow"><code>docker build</code>→</div>
  <div class="fstep"><div class="ftag">Imagem</div><div class="fbig">🍲 Prato pronto</div><div class="fdesc">pacote congelado, somente leitura</div></div>
  <div class="arrow"><code>docker run</code>→</div>
  <div class="fstep hot"><div class="ftag">Container</div><div class="fbig">🍽️ Prato servido</div><div class="fdesc">a imagem em execução</div></div>
</div>
<p class="foot-note">Uma receita gera muitos pratos iguais: <b>uma imagem → quantos containers você quiser</b>.</p>"""))

S.append(slide("Conceito", "O que é um Dockerfile", f"""
<div class="two wide-left">
  <div>{bullets([
    "Um arquivo de <b>texto simples</b>, chamado exatamente <code>Dockerfile</code> (D maiúsculo, sem extensão).",
    "Cada linha é uma <b>instrução</b> (em MAIÚSCULAS por convenção) seguida dos argumentos.",
    "O Docker lê de <b>cima para baixo</b>, em ordem.",
    "Instruções como <code>RUN</code> e <code>COPY</code> criam uma <b>nova camada</b> da imagem.",
    "Linhas que começam com <code>#</code> são comentários.",
    "Dá para escrever com o <code>nano</code>, como qualquer arquivo.",
  ])}</div>
  <div>{code('''# Dockerfile
FROM nginx:alpine

COPY index.html /usr/share/nginx/html/

EXPOSE 80

CMD ["nginx", "-g", "daemon off;"]''', title="~/meu-app/Dockerfile")}</div>
</div>"""))

S.append(slide("Anatomia", "As instruções que vamos usar", f"""
<div class="instr">
  <div><code>FROM</code><span>imagem base</span></div>
  <div><code>RUN</code><span>executa no build</span></div>
  <div><code>COPY</code><span>leva arquivos do host</span></div>
  <div><code>WORKDIR</code><span>pasta de trabalho</span></div>
  <div><code>ENV</code><span>variável de ambiente</span></div>
  <div><code>EXPOSE</code><span>documenta a porta</span></div>
  <div><code>CMD</code><span>roda ao iniciar</span></div>
</div>
<p class="foot-note">O Docker executa de cima para baixo. Mudar a ordem muda o resultado e também o <b>cache</b> do build.</p>"""))

S.append(slide("Instrução 1", "FROM: o ponto de partida", f"""
<div class="two">
  <div>{bullets([
    "Toda imagem parte de <b>outra imagem</b>. <code>FROM</code> escolhe qual.",
    "É sempre a <b>primeira instrução</b> do Dockerfile.",
    "Pode ser um sistema mínimo (<code>ubuntu</code>, <code>alpine</code>) ou algo já pronto (<code>nginx</code>, <code>python</code>).",
    "O que vem depois dos dois-pontos é a <b>tag</b>: a versão da imagem.",
  ])}</div>
  <div>{code('''FROM nginx:alpine      # nginx sobre Alpine (leve)
FROM ubuntu:24.04      # Ubuntu, versão 24.04
FROM python:3.12-slim  # Python pronto''')}
  <div class="callout">Sem tag, o Docker assume <code>:latest</code>, que pode mudar sem aviso. Prefira uma tag explícita.</div></div>
</div>"""))

S.append(slide("Instrução 2", "RUN: executa durante o build", f"""
<div class="two">
  <div>{bullets([
    "Roda um comando <b>uma vez, na hora do <code>docker build</code></b>.",
    "O resultado é gravado como uma <b>nova camada</b> da imagem.",
    "É assim que se instala pacotes dentro da imagem.",
    "Junte comandos relacionados com <code>&amp;&amp;</code>: menos camadas, imagem menor.",
  ])}</div>
  <div>{code('''FROM ubuntu:24.04
RUN apt-get update && \\
    apt-get install -y curl''')}
  <div class="callout warn"><b>Use <code>-y</code>!</b> Durante o build ninguém está ali para digitar “Y” na pergunta do apt. Sem ele, o build falha.</div></div>
</div>"""))

S.append(slide("Instrução 3", "COPY: do seu computador para a imagem", f"""
{code('''COPY index.html /usr/share/nginx/html/
# origem: index.html (no host)  →  destino: pasta dentro da imagem''')}
<div class="two" style="margin-top:22px">
  <div>{bullets([
    "A origem é relativa à pasta do <b>contexto do build</b> (o <code>.</code> do <code>docker build</code>).",
    "Destino terminado em <code>/</code> é pasta: o arquivo entra com o mesmo nome.",
    "<code>COPY . .</code> copia a pasta inteira para o diretório atual da imagem.",
  ])}</div>
  <div class="card soft"><div class="ct">COPY × ADD</div><div class="cd"><code>ADD</code> faz o mesmo que <code>COPY</code> e ainda baixa URLs e descompacta <code>.tar</code>. <b>Na prática, prefira <code>COPY</code></b>: é mais simples e previsível.</div></div>
</div>"""))

S.append(slide("Instruções 4 e 5", "WORKDIR e ENV", f"""
<div class="two">
  <div class="card"><div class="ct"><code>WORKDIR</code>: a pasta de trabalho</div><div class="cd">Define a pasta “atual” para as instruções seguintes (<code>RUN</code>, <code>COPY</code>, <code>CMD</code>). É como um <code>cd</code> permanente, e cria a pasta se ela não existir.</div>
  {code('WORKDIR /app')}</div>
  <div class="card"><div class="ct"><code>ENV</code>: variável de ambiente</div><div class="cd">Define uma variável que fica disponível no build e em <b>todo container</b> criado a partir da imagem.</div>
  {code('ENV SITE_TITLE="Equipe 01"')}</div>
</div>
<p class="foot-note">Juntos: <code>WORKDIR /app</code> → <code>COPY . .</code> copia tudo para <code>/app</code>.</p>"""))

S.append(slide("Instrução 6", "EXPOSE: só documenta a porta", f"""
<div class="two">
  <div><div class="lbl">No Dockerfile</div>{code('EXPOSE 80')}
  <p class="cap">Avisa: “esta imagem escuta na porta 80”. <b>Não publica nada sozinho.</b></p></div>
  <div><div class="lbl blue">No docker run</div>{code('$ docker run -p 8080:80 meu-site:v1')}
  <p class="cap">Quem publica de verdade é o <code>-p</code>: <b>porta do host : porta do container</b>.</p></div>
</div>
<div class="callout">Lembra do laboratório? Dentro da VM vocês publicavam na <code>8080</code>, e a VM repassava para a porta da equipe no host. O <code>-p</code> é que liga as duas pontas.</div>"""))

S.append(slide("Instrução 7", "CMD: o que roda quando o container inicia", f"""
{code('CMD ["nginx", "-g", "daemon off;"]   # formato "exec" (lista), o preferido')}
<div class="vs" style="margin-top:24px">
  <div class="card"><div class="ct"><code>RUN</code></div><div class="cd">Roda <b>no build</b>, uma vez. O resultado vira camada da imagem.<br><i>Ex.: instalar pacotes.</i></div></div>
  <div class="vsx">×</div>
  <div class="card blue"><div class="ct"><code>CMD</code></div><div class="cd">Roda <b>toda vez que o container inicia</b>. Só vale o último <code>CMD</code> do arquivo.<br><i>Ex.: subir o servidor.</i></div></div>
</div>
<p class="foot-note"><code>ENTRYPOINT</code>, em uma frase: é um comando fixo; o <code>CMD</code> pode ser trocado no <code>docker run imagem outro-comando</code>, o <code>ENTRYPOINT</code> não.</p>"""))

S.append(slide("Outro exemplo", "Não é só para sites: uma aplicação Python", f"""
<div class="two wide-right">
  <div>{code('''FROM python:3.12-slim

WORKDIR /app
ENV SAUDACAO="Olá, turma!"

COPY app.py .

CMD ["python", "app.py"]''', title="Dockerfile")}
  {code('''import os
print(os.environ["SAUDACAO"])''', title="app.py")}</div>
  <div>{bullets([
    "<code>FROM</code>: já vem com o Python instalado.",
    "<code>WORKDIR /app</code>: tudo acontece em <code>/app</code>.",
    "<code>ENV</code>: a variável existe dentro do container.",
    "<code>COPY app.py .</code>: o <code>.</code> aqui é o WORKDIR (<code>/app</code>).",
    "<code>CMD</code>: ao iniciar, roda o programa.",
  ])}
  {code('''$ docker build -t saudacao:v1 .
$ docker run saudacao:v1
Olá, turma!''')}</div>
</div>"""))

S.append(slide("O comando", "docker build: transforma a receita em imagem", f"""
{code('$ docker build -t meu-site:v1 .', cls="big")}
<div class="parts">
  <div><code>docker build</code><span>roda o construtor de imagens</span></div>
  <div><code>-t meu-site:v1</code><span>dá <b>nome:tag</b> para a imagem (sem tag → <code>latest</code>)</span></div>
  <div><code>.</code><span>o <b>contexto</b>: a pasta com o Dockerfile e os arquivos que o COPY pode usar. <b>Não esqueça o ponto!</b></span></div>
</div>
<p class="foot-note">Depois: <code>docker images</code> lista as imagens locais e <code>docker run meu-site:v1</code> cria um container a partir dela.</p>"""))

S.append(slide("Mão na massa", "Do zero ao site no ar", code('''$ mkdir ~/meu-app && cd ~/meu-app
$ nano index.html                     # <h1>Site da Equipe 01</h1>
$ nano Dockerfile                     # FROM nginx:alpine + COPY + EXPOSE
$ sudo docker build -t meu-site:v1 .
 => [1/2] FROM docker.io/library/nginx:alpine
 => [2/2] COPY index.html /usr/share/nginx/html/
 => naming to docker.io/library/meu-site:v1
$ sudo docker images
REPOSITORY   TAG   IMAGE ID       SIZE
meu-site     v1    3f2a9c1b7e10   48MB
$ sudo docker run -d --name meusite -p 8080:80 meu-site:v1
$ curl localhost:8080
<h1>Site da Equipe 01</h1>''', title="team01@vm: ~/meu-app")))

S.append(slide("Pense antes de ver", "Editei o index.html depois do build. O site muda?", f"""
<p class="lead">O container <code>meusite</code> está rodando a imagem <code>meu-site:v1</code>. Agora eu abro o <code>index.html</code> com o <code>nano</code>, troco o texto e salvo. Rodo <code>curl localhost:8080</code> de novo…</p>
<div class="two">
  <div class="card"><div class="ct">🅰️ Sim, aparece o texto novo</div><div class="cd">Igual acontecia com o bind mount.</div></div>
  <div class="card"><div class="ct">🅱️ Não, continua o texto antigo</div><div class="cd">Alguma coisa ainda precisa acontecer.</div></div>
</div>
<p class="foot-note center">Vote com a mão levantada. A resposta está no próximo slide.</p>"""))

S.append(slide("Resposta", "Não muda: o conteúdo foi congelado na imagem", f"""
<div class="two">
  <div>{bullets([
    "O <code>COPY</code> tirou uma <b>cópia</b> do arquivo no momento do build.",
    "Editar o arquivo no host não mexe na imagem: ela é <b>somente leitura</b>.",
    "Para mudar: <b>reconstruir</b> a imagem e <b>recriar</b> o container.",
    "Diferente do bind mount, que é a <b>mesma pasta</b> vista dos dois lados.",
  ])}</div>
  <div>{code('''$ nano index.html                  # muda o texto
$ sudo docker build -t meu-site:v2 .
$ sudo docker rm -f meusite
$ sudo docker run -d --name meusite \\
    -p 8080:80 meu-site:v2
$ curl localhost:8080              # agora sim!''')}</div>
</div>"""))

S.append(slide("Por baixo dos panos", "Camadas e cache: a ordem importa", f"""
<div class="two">
  <div><div class="stack">
    <div class="ly top">CMD [...]</div>
    <div class="ly chg">COPY index.html …  <small>← mudou: refaz daqui pra cima</small></div>
    <div class="ly ok">RUN apt-get install …  <small>CACHED</small></div>
    <div class="ly ok">FROM ubuntu:24.04  <small>CACHED</small></div>
  </div></div>
  <div>{bullets([
    "Cada instrução vira uma camada, e o Docker guarda cada uma em <b>cache</b>.",
    "No próximo build, linhas que não mudaram são <b>reaproveitadas</b> (<code>CACHED</code>).",
    "A partir da <b>primeira linha que mudou</b>, tudo abaixo dela é refeito.",
    "<b>Boa prática:</b> o que muda pouco (FROM, pacotes) em cima; o que muda sempre (seu código) por último.",
  ])}</div>
</div>"""))

S.append(slide("Ligando com a aula passada", "Imagem × volume: o que vai onde?", f"""
<table class="tbl">
  <tr><th></th><th>Na imagem (Dockerfile + COPY)</th><th>Num volume (bind mount / named volume)</th></tr>
  <tr><td>Quando entra</td><td>No <code>docker build</code></td><td>No <code>docker run</code> (<code>-v</code>)</td></tr>
  <tr><td>Pode mudar com o container rodando?</td><td>Não. Precisa reconstruir</td><td>Sim. Muda na hora</td></tr>
  <tr><td>Sobrevive ao <code>docker rm</code>?</td><td>Sim, está na imagem</td><td>Sim, mora fora do container</td></tr>
  <tr><td>Bom para</td><td>Código e arquivos da aplicação</td><td>Dados: banco, uploads, logs</td></tr>
</table>
<p class="foot-note">Regra de bolso: <b>o que é a aplicação vai na imagem; o que a aplicação produz vai no volume.</b></p>"""))

S.append(slide("Antes de sair construindo", ".dockerignore e boas práticas", f"""
<div class="two">
  <div class="card"><div class="ct"><code>.dockerignore</code></div><div class="cd">Igual ao <code>.gitignore</code>, mas para o build: o que estiver listado <b>não entra no contexto</b> (nem na imagem). Build mais rápido, imagem mais limpa, sem vazar segredos.</div>
  {code('''# .dockerignore
.git
*.log
node_modules/
.env''')}</div>
  <div>{bullets([
    "Prefira imagens base <b>enxutas</b> (<code>alpine</code>, <code>-slim</code>).",
    "Junte <code>RUN</code>s relacionados com <code>&amp;&amp;</code>.",
    "Use tags explícitas (<code>v1</code>, <code>v2</code>), não <code>latest</code>.",
    "O que muda pouco em cima, o que muda muito embaixo.",
    "Nunca coloque senhas no Dockerfile: ele vira parte da imagem.",
  ])}</div>
</div>"""))

S.append(slide("Quando dá errado", "Erros mais comuns (e o que fazer)", cards([
    dict(t="“requires exactly 1 argument”", d="Esqueceu o <code>.</code> no final do <code>docker build -t nome:tag .</code>", tone="red"),
    dict(t="“Dockerfile: no such file”", d="Está na pasta errada, ou o arquivo tem outro nome (<code>dockerfile</code>, <code>Dockerfile.txt</code>). Confira com <code>ls</code>.", tone="red"),
    dict(t="COPY: “…: not found”", d="O arquivo não está dentro da pasta do contexto, ou o nome está diferente.", tone="red"),
    dict(t="Mudei o arquivo e nada mudou", d="A imagem é uma foto do build. Reconstrua e recrie o container.", tone="amber"),
    dict(t="“port is already allocated”", d="Outro container já usa a porta. <code>docker ps</code> e remova o antigo com <code>docker rm -f</code>.", tone="amber"),
    dict(t="“permission denied … docker.sock”", d="Seu usuário não está no grupo <code>docker</code>: use <code>sudo docker ...</code>", tone="amber"),
], cols=3)))

S.append(slide("Guia rápido", "Comandos da aula", f"""
<table class="tbl cmds">
  <tr><td><code>docker build -t nome:tag .</code></td><td>constrói a imagem a partir do Dockerfile da pasta atual</td></tr>
  <tr><td><code>docker images</code></td><td>lista as imagens locais</td></tr>
  <tr><td><code>docker run -d -p 8080:80 --name x nome:tag</code></td><td>cria e inicia um container a partir da imagem</td></tr>
  <tr><td><code>docker ps</code> / <code>docker ps -a</code></td><td>containers rodando / todos, inclusive parados</td></tr>
  <tr><td><code>docker rm -f x</code></td><td>remove o container (mesmo rodando)</td></tr>
  <tr><td><code>docker rmi nome:tag</code></td><td>remove uma imagem</td></tr>
  <tr><td><code>docker history nome:tag</code></td><td>mostra as camadas da imagem</td></tr>
</table>"""))

S.append(slide("Mão na massa", "Atividade de hoje", f"""
<p class="lead">Cada equipe, na própria VM (via SSH), vai construir e rodar a <b>própria imagem</b>.</p>
<div class="steps">
  <div><b>1</b><span>Escrever <code>index.html</code></span><small>conteúdo da equipe, com nano</small></div>
  <div><b>2</b><span>Escrever o <code>Dockerfile</code></span><small>FROM + COPY + EXPOSE</small></div>
  <div><b>3</b><span><code>docker build</code></span><small><code>-t meu-site:v1 .</code></small></div>
  <div><b>4</b><span><code>docker run</code></span><small><code>-p 8080:80</code> e testar</small></div>
  <div><b>5</b><span>Versão <code>v2</code></span><small>editar, reconstruir, recriar</small></div>
</div>
<p class="foot-note">Roteiro completo, portas de cada equipe e perguntas: atividade impressa de hoje.</p>"""))

S.append(slide("Resumo", "Dockerfile em uma frase", """
<blockquote>“O Dockerfile é a receita; o <code>docker build</code> cozinha a imagem; o <code>docker run</code> serve o container.”</blockquote>
<div class="grid g3" style="margin-top:34px">
  <div class="card"><div class="ct">Imagem</div><div class="cd">Somente leitura, em camadas. Muda só com um novo build.</div></div>
  <div class="card"><div class="ct">Container</div><div class="cd">Imagem em execução + camada gravável efêmera.</div></div>
  <div class="card"><div class="ct">Volume</div><div class="cd">Dados fora do container, que sobrevivem ao <code>docker rm</code>.</div></div>
</div>"""))

S.append(dict(kahoot=True, body="""
<div class="eyebrow">Atividade final</div>
<h1>Hora do Kahoot!</h1>
<p class="sub">30 perguntas sobre tudo o que vimos, com foco em Dockerfile</p>
<div class="kgrid">
  <div><b>1</b>Abra <span>kahoot.it</span> no celular</div>
  <div><b>2</b>Digite o <span>PIN</span> que aparece na tela</div>
  <div><b>3</b>Use o <span>nome da equipe</span> ou o seu</div>
</div>
<p class="hint">Velocidade conta, mas acertar conta mais.</p>"""))

S.append(dict(cover=True, end=True, body="""
<div class="eyebrow">Conclusão</div>
<h1>Agora a imagem é sua.</h1>
<p class="sub">Receita no Dockerfile, imagem com <code>docker build</code>, container com <code>docker run</code>, e dados no volume.</p>
<div class="pill">Perguntas &amp; Dúvidas?</div>"""))

# ------------------------------------------------------------------ CSS
CSS = r"""
@page { size: 1280px 720px; margin: 0; }
* { box-sizing: border-box; margin: 0; padding: 0; }
:root { --navy:#0f172a; --ink:#1e293b; --muted:#64748b; --blue:#0284c7; --blue2:#0369a1;
  --soft:#e0f2fe; --line:#e2e8f0; --card:#f8fafc; --red:#e11d48; --green:#16a34a; --amber:#d97706; }
body { font-family: Inter, sans-serif; color: var(--ink); background: #fff; }
.slide { width:1280px; height:720px; position:relative; overflow:hidden; page-break-after:always;
  padding: 46px 64px 40px; background:#fff; }
.slide:last-child { page-break-after: auto; }
.body { position:absolute; top:132px; bottom:48px; left:64px; right:64px; display:flex; flex-direction:column; justify-content:center; }
.kicker { font-size:13px; font-weight:700; letter-spacing:.12em; text-transform:uppercase; color:var(--blue); }
h2 { font-size:34px; font-weight:800; color:var(--navy); margin:6px 0 26px; letter-spacing:-.01em; }
.num { position:absolute; top:44px; right:64px; font-size:12px; font-weight:600; color:var(--blue2);
  background:var(--soft); padding:5px 12px; border-radius:999px; }
.footer { position:absolute; bottom:18px; left:64px; right:64px; font-size:11px; color:#94a3b8;
  display:flex; justify-content:space-between; }
code { white-space:nowrap; font-family:"DejaVu Sans Mono", monospace; font-size:.88em; background:#eef2f7; color:#0f3a5f;
  padding:1px 6px; border-radius:5px; }
.lead { font-size:21px; line-height:1.5; color:#334155; margin-bottom:24px; max-width:1100px; }
.foot-note { margin-top:26px; font-size:18px; color:#334155; border-left:4px solid var(--blue);
  padding:10px 16px; background:#f0f9ff; border-radius:0 8px 8px 0; }
.foot-note.center { text-align:center; border:none; background:none; color:var(--muted); }
.bl { list-style:none; }
.bl li { font-size:21px; line-height:1.45; padding:8px 0 8px 30px; position:relative; color:#334155; }
.bl li::before { content:""; position:absolute; left:4px; top:19px; width:10px; height:10px;
  border-radius:3px; background:var(--blue); }
.two { display:grid; grid-template-columns:1fr 1fr; gap:36px; align-items:start; }
.two.wide-left { grid-template-columns:1.15fr .85fr; }
.two.wide-right { grid-template-columns:1fr 1fr; }
.grid { display:grid; gap:18px; }
.g3 { grid-template-columns:repeat(3,1fr); } .g2 { grid-template-columns:repeat(2,1fr); }
.card { background:var(--card); border:1px solid var(--line); border-radius:12px; padding:18px 20px; }
.card.soft { background:#f0f9ff; border-color:#bae6fd; }
.card.blue { background:#f0f9ff; border-color:#7dd3fc; }
.card.red { border-top:4px solid var(--red); } .card.amber { border-top:4px solid var(--amber); }
.ct { font-size:20px; font-weight:700; color:var(--navy); margin-bottom:8px; }
.cd { font-size:17px; line-height:1.45; color:#475569; }
.card .code { margin-top:14px; }
.code { background:#0b1220; border-radius:12px; overflow:hidden; box-shadow:0 6px 18px rgba(15,23,42,.18); }
.code pre { font-family:"DejaVu Sans Mono", monospace; font-size:17px; line-height:1.6; color:#e2e8f0;
  padding:16px 20px; white-space:pre; }
.code.big pre { font-size:28px; padding:22px 28px; }
.code .bar { background:#1e293b; padding:8px 14px; display:flex; align-items:center; gap:7px; }
.code .bar i { width:11px; height:11px; border-radius:50%; background:#475569; display:inline-block; }
.code .bar i:nth-child(1){background:#f87171}.code .bar i:nth-child(2){background:#fbbf24}.code .bar i:nth-child(3){background:#4ade80}
.code .bar span { color:#94a3b8; font-size:12px; margin-left:10px; font-family:"DejaVu Sans Mono", monospace; }
.code .k { color:#f472b6; font-weight:700; } .code .s { color:#fcd34d; } .code .c { color:#64748b; }
.code .p { color:#4ade80; } .code .d { color:#38bdf8; } .code .m { color:#94a3b8; } .code .ok { color:#4ade80; font-weight:700; }
.lbl { font-size:12px; font-weight:700; letter-spacing:.1em; text-transform:uppercase; color:var(--muted); margin-bottom:10px; }
.lbl.blue { color:var(--blue); }
.cap { font-size:18px; color:#475569; margin-top:12px; line-height:1.45; }
.callout { margin-top:20px; font-size:18px; line-height:1.45; background:#f0f9ff; border:1px solid #bae6fd;
  border-radius:10px; padding:12px 16px; color:#0c4a6e; }
.callout.warn { background:#fff7ed; border-color:#fed7aa; color:#7c2d12; }
.agenda { display:grid; grid-template-columns:1fr 1fr; gap:14px 48px; margin-top:10px; }
.agenda div { font-size:23px; font-weight:700; color:var(--navy); padding:14px 18px; border-radius:10px;
  background:var(--card); border:1px solid var(--line); }
.agenda b { color:var(--blue); margin-right:6px; }
.agenda span { display:block; font-size:16px; font-weight:400; color:var(--muted); margin-top:4px; }
.flow { display:flex; align-items:stretch; gap:14px; margin-top:30px; }
.fstep { flex:1; background:var(--card); border:1px solid var(--line); border-radius:14px; padding:44px 20px; text-align:center; }
.fstep.hot { background:#f0f9ff; border-color:#7dd3fc; }
.ftag { font-size:13px; font-weight:700; letter-spacing:.1em; text-transform:uppercase; color:var(--blue); }
.fbig { font-size:30px; font-weight:800; color:var(--navy); margin:14px 0 10px; }
.fdesc { font-size:18px; color:var(--muted); }
.arrow { display:flex; align-items:center; font-size:22px; font-weight:700; color:var(--blue); white-space:nowrap; }
.arrow code { font-size:14px; margin-right:4px; }
.instr { display:grid; grid-template-columns:repeat(7,1fr); gap:12px; margin-top:30px; }
.instr div { background:var(--card); border:1px solid var(--line); border-top:5px solid var(--blue); border-radius:12px;
  padding:40px 8px; text-align:center; }
.instr code { display:block; font-size:19px; font-weight:700; background:none; color:var(--navy); padding:0; }
.instr span { display:block; font-size:16px; color:var(--muted); margin-top:12px; }
.vs { display:grid; grid-template-columns:1fr 50px 1fr; align-items:center; }
.vsx { text-align:center; font-size:30px; color:var(--muted); font-weight:800; }
.parts { margin-top:28px; display:grid; gap:12px; }
.parts div { display:grid; grid-template-columns:260px 1fr; align-items:center; gap:20px; padding:14px 18px;
  background:var(--card); border:1px solid var(--line); border-radius:10px; font-size:18px; color:#334155; }
.parts code { font-size:19px; font-weight:700; justify-self:start; }
.stack { display:flex; flex-direction:column; gap:8px; }
.ly { font-family:"DejaVu Sans Mono", monospace; font-size:18px; padding:22px 20px; border-radius:10px; color:#fff;
  display:flex; justify-content:space-between; align-items:center; }
.ly small { font-family:Inter, sans-serif; font-size:13px; font-weight:700; }
.ly.top { background:#334155; } .ly.chg { background:var(--red); } .ly.ok { background:#0369a1; }
.tbl { width:100%; border-collapse:collapse; font-size:19px; }
.tbl th { background:var(--blue2); color:#fff; text-align:left; padding:12px 14px; font-weight:700; }
.tbl td { padding:14px 16px; border-bottom:1px solid var(--line); color:#334155; }
.tbl tr:nth-child(even) td { background:#f8fafc; }
.tbl td:first-child { font-weight:700; color:var(--navy); }
.tbl.cmds td:first-child { width:46%; }
.tbl.cmds td:first-child code { font-size:16px; }
.steps { display:grid; grid-template-columns:repeat(5,1fr); gap:14px; }
.steps div { background:var(--card); border:1px solid var(--line); border-radius:12px; padding:30px 14px; text-align:center; }
.steps b { display:inline-flex; width:42px; height:42px; border-radius:50%; background:var(--blue); color:#fff;
  align-items:center; justify-content:center; font-size:20px; margin-bottom:12px; }
.steps span { display:block; font-size:19px; font-weight:700; color:var(--navy); }
.steps small { display:block; font-size:16px; color:var(--muted); margin-top:8px; }
blockquote { font-size:28px; line-height:1.4; color:var(--blue2); font-weight:600; text-align:center;
  border-left:5px solid var(--blue); background:#f0f9ff; padding:30px 40px; border-radius:0 12px 12px 0; }
/* capa / encerramento / kahoot */
.slide.cover { background:var(--navy); color:#fff; display:flex; flex-direction:column; justify-content:center; padding:0 90px; }
.slide.cover.end { align-items:center; text-align:center; }
.eyebrow { font-size:14px; font-weight:700; letter-spacing:.14em; text-transform:uppercase; color:#38bdf8; }
.cover h1, .kahoot h1 { font-size:66px; font-weight:800; letter-spacing:-.02em; margin:14px 0 12px; }
.cover .sub { font-size:22px; color:#cbd5e1; max-width:900px; line-height:1.4; }
.cover .sub code { background:#1e293b; color:#7dd3fc; }
.cover-code { margin-top:36px; max-width:720px; border:1px solid #1e293b; }
.pill { margin-top:30px; background:var(--blue); color:#fff; padding:12px 28px; border-radius:999px; font-weight:700; font-size:18px; }
.slide.kahoot { background:#46178f; color:#fff; display:flex; flex-direction:column; justify-content:center; align-items:center; text-align:center; }
.kahoot .eyebrow { color:#fde68a; }
.kahoot .sub { font-size:22px; color:#e9d5ff; }
.kgrid { display:grid; grid-template-columns:repeat(3,260px); gap:20px; margin-top:40px; }
.kgrid div { background:rgba(255,255,255,.1); border:1px solid rgba(255,255,255,.25); border-radius:16px; padding:24px 18px; font-size:18px; line-height:1.4; }
.kgrid b { display:block; font-size:34px; color:#fde68a; margin-bottom:6px; }
.kgrid span { display:block; font-weight:800; font-size:22px; }
.hint { margin-top:30px; color:#e9d5ff; font-size:17px; }
"""

# ------------------------------------------------------------------ render
pages = []
n = len(S)
for i, s in enumerate(S, 1):
    if s.get("cover"):
        cls = "cover end" if s.get("end") else "cover"
        pages.append(f'<section class="slide {cls}">{s["body"]}</section>')
    elif s.get("kahoot"):
        pages.append(f'<section class="slide kahoot">{s["body"]}</section>')
    else:
        pages.append(
            f'<section class="slide {s["cls"]}"><div class="kicker">{s["kicker"]}</div>'
            f'<h2>{s["title"]}</h2><div class="num">Slide {i:02d}</div><div class="body">{s["body"]}</div>'
            f'<div class="footer"><span>{TITLE}</span><span>{i}/{n}</span></div></section>')

doc = f"""<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><title>Slides Dockerfile</title>
<style>{CSS}</style></head><body>{''.join(pages)}</body></html>"""
OUT.mkdir(parents=True, exist_ok=True)
(OUT / "Slides_Dockerfile.html").write_text(doc, encoding="utf-8")

from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(viewport={"width": 1280, "height": 720})
    pg.goto((OUT / "Slides_Dockerfile.html").resolve().as_uri())
    pg.wait_for_timeout(300)
    # checagem de overflow: elementos que passam da borda do slide
    issues = pg.evaluate("""() => {
      const out = [];
      document.querySelectorAll('.slide').forEach((s, i) => {
        const r = s.getBoundingClientRect();
        s.querySelectorAll('*').forEach(el => {
          const e = el.getBoundingClientRect();
          if (e.width && (e.bottom > r.bottom - 40 || e.right > r.right - 40) && !el.closest('.footer') && !el.classList.contains('num'))
            out.push(`slide ${i+1}: <${el.tagName.toLowerCase()} class=${el.className}> bottom=${Math.round(e.bottom-r.top)} right=${Math.round(e.right-r.left)}`);
          if (el.scrollWidth > el.clientWidth + 2 && getComputedStyle(el).overflow !== 'visible')
            out.push(`slide ${i+1}: scroll overflow in <${el.tagName.toLowerCase()} class=${el.className}>`);
        });
      });
      return out;
    }""")
    print("\n".join(issues[:60]) or "sem overflow")
    pg.pdf(path=str(OUT / "Slides_Dockerfile.pdf"), width="1280px", height="720px", print_background=True)
    b.close()
print("slides:", n)
