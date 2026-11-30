"""Ilustrações (SVG) do deck da Semana 14 — Redes no Docker.

Cada função devolve um texto SVG pronto para o `Deck.figure(...)`.
As figuras usam sempre a mesma história: a loja online da turma (`site` + `banco`).
"""
import html

INK, MUTED, NAVY = "#142c45", "#5d6f82", "#12304b"
BLUE, ORANGE, GREEN, RED, GRAY = "#2b7fb5", "#f07c2b", "#1f9d55", "#d64545", "#6b7f93"
LINE = "#c9d5e1"
SANS = "Carlito, Lato, sans-serif"
MONO = "Liberation Mono, DejaVu Sans Mono, monospace"

_DEFS = "<defs>" + "".join(
    f'<marker id="seta-{n}" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6.5" markerHeight="6.5" '
    f'orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="{c}"/></marker>'
    for n, c in (("blue", BLUE), ("orange", ORANGE), ("green", GREEN), ("red", RED), ("gray", GRAY))) + "</defs>"
_NAME = {BLUE: "blue", ORANGE: "orange", GREEN: "green", RED: "red", GRAY: "gray"}


def svg(w, h, *parts):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img">{_DEFS}'
            + "".join(parts) + "</svg>")


def T(x, y, s, size=13, fill=INK, weight=400, anchor="middle", mono=False, italic=False):
    st = ' font-style="italic"' if italic else ""
    return (f'<text x="{x}" y="{y}" font-family="{MONO if mono else SANS}" font-size="{size}" font-weight="{weight}" '
            f'fill="{fill}" text-anchor="{anchor}"{st}>{html.escape(s, quote=False)}</text>')


def container(x, y, w, h, name, lines=(), color=BLUE, mono_lines=False):
    """Um container: faixa colorida com o nome e, embaixo, o que ele faz."""
    out = (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="9" fill="{color}"/>'
           f'<rect x="{x+2}" y="{y+26}" width="{w-4}" height="{h-28}" rx="7" fill="#fff"/>'
           + T(x + w / 2, y + 18, name, 14, "#fff", 700, mono=True))
    body = h - 28
    y0 = y + 26 + (body - len(lines) * 17) / 2 + 13
    for i, l in enumerate(lines):
        out += T(x + w / 2, y0 + i * 17, l, 13 if mono_lines else 14.5, INK, 400, mono=mono_lines)
    return out


def net(x, y, w, h, label, color=BLUE, fill="#e7f1f9", opacity=1):
    """Uma rede Docker: área tracejada com o nome numa etiqueta."""
    lw = len(label) * 7.4 + 22
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="14" fill="{fill}" fill-opacity="{opacity}" '
            f'stroke="{color}" stroke-width="2" stroke-dasharray="7 5"/>'
            f'<rect x="{x+16}" y="{y-11}" width="{lw}" height="22" rx="11" fill="{color}"/>'
            + T(x + 16 + lw / 2, y + 4, label, 12, "#fff", 700, mono=True))


def host(x, y, w, h, label="COMPUTADOR (HOST)"):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="#f5f8fb" stroke="{LINE}" stroke-width="2"/>'
            f'<text x="{x+16}" y="{y+21}" font-family="{SANS}" font-size="11" font-weight="700" letter-spacing="1.6" '
            f'fill="{MUTED}">{label}</text>')


def door(x, y, label, color=ORANGE):
    """Uma porta publicada na 'parede' do computador."""
    return (f'<rect x="{x-7}" y="{y-18}" width="14" height="36" rx="3" fill="{color}"/>'
            + T(x - 12, y - 24, label, 11.5, color if color == RED else "#b4530e", 700, "end", mono=True))


def arrow(x1, y1, x2, y2, color=BLUE, label=None, dy=-8, dash=False, mark=None, mono=False, lx=None, w=2.5):
    d = ' stroke-dasharray="6 5"' if dash else ""
    out = (f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{color}" stroke-width="{w}"{d} '
           f'marker-end="url(#seta-{_NAME[color]})"/>')
    mx, my = (x1 + x2) / 2, (y1 + y2) / 2
    if label:
        dark = {BLUE: "#1d5f8c", GREEN: "#167542", RED: "#b53030", ORANGE: "#b4530e", GRAY: MUTED}[color]
        out += T(lx if lx is not None else mx, my + dy, label, 12.5, dark, 700, mono=mono)
    if mark:
        out += badge(mx, my, mark)
    return out


def badge(cx, cy, kind):
    """Selo redondo: 'no' (X vermelho), 'ok' (certo verde) ou 'warn' (! vermelho)."""
    if kind == "ok":
        return (f'<circle cx="{cx}" cy="{cy}" r="11" fill="{GREEN}" stroke="#fff" stroke-width="2"/>'
                f'<path d="M{cx-5} {cy}l3.6 3.8l6.4-7.4" fill="none" stroke="#fff" stroke-width="2.6" '
                f'stroke-linecap="round" stroke-linejoin="round"/>')
    if kind == "warn":
        return (f'<circle cx="{cx}" cy="{cy}" r="11" fill="{RED}" stroke="#fff" stroke-width="2"/>'
                + T(cx, cy + 5, "!", 15, "#fff", 700))
    return (f'<circle cx="{cx}" cy="{cy}" r="11" fill="{RED}" stroke="#fff" stroke-width="2"/>'
            f'<path d="M{cx-4.5} {cy-4.5}l9 9M{cx+4.5} {cy-4.5}l-9 9" stroke="#fff" stroke-width="2.6" stroke-linecap="round"/>')


def person(cx, cy, label, color=BLUE):
    return (f'<circle cx="{cx}" cy="{cy-13}" r="9.5" fill="{color}"/>'
            f'<path d="M{cx-17} {cy+17}q0-21 17-21q17 0 17 21z" fill="{color}"/>'
            + T(cx, cy + 35, label, 13.5, INK, 700))


def browser(x, y, w, h, url, sub="do cliente"):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="9" fill="#fff" stroke="#9fb0c2" stroke-width="2"/>'
            f'<path d="M{x+1} {y+24}v-14a9 9 0 0 1 9-9h{w-20}a9 9 0 0 1 9 9v14z" fill="#e3eaf2"/>'
            f'<circle cx="{x+13}" cy="{y+12.5}" r="3.5" fill="#ff5f57"/><circle cx="{x+25}" cy="{y+12.5}" r="3.5" fill="#febc2e"/>'
            f'<circle cx="{x+37}" cy="{y+12.5}" r="3.5" fill="#28c840"/>'
            f'<rect x="{x+48}" y="{y+5}" width="{w-58}" height="15" rx="7.5" fill="#fff"/>'
            + T(x + 48 + (w - 58) / 2, y + 16, url, 10, MUTED, 400, mono=True)
            + T(x + w / 2, y + 24 + (h - 24) / 2 + 1, "Navegador", 14.5, INK, 700)
            + T(x + w / 2, y + 24 + (h - 24) / 2 + 18, sub, 12, MUTED))


def cloud(cx, cy, label="Internet"):
    return (f'<g fill="#dfe8f1"><circle cx="{cx-20}" cy="{cy+4}" r="17"/><circle cx="{cx}" cy="{cy-8}" r="22"/>'
            f'<circle cx="{cx+22}" cy="{cy+4}" r="16"/><rect x="{cx-22}" y="{cy+2}" width="46" height="19"/></g>'
            + T(cx, cy + 9, label, 12.5, INK, 700))


def caption(x, y, text, kind):
    """Legenda com selo (ok / no) à esquerda, centralizada em x."""
    wtxt = len(text) * 6.7
    x0 = x - (wtxt + 30) / 2
    return badge(x0 + 11, y - 5, kind) + T(x0 + 30, y, text, 14, "#167542" if kind == "ok" else "#b53030", 700, "start")


# --------------------------------------------------------------------------------------------
# Figuras
# --------------------------------------------------------------------------------------------

def loja():
    """Por que precisamos de rede: a loja tem duas partes que conversam."""
    return svg(856, 236,
               browser(26, 62, 176, 104, "loja-da-turma.com"),
               arrow(210, 100, 312, 100, BLUE, "1. pede a página"),
               arrow(312, 132, 210, 132, GRAY, "4. página pronta", dy=18, dash=True),
               container(318, 56, 206, 116, "site", ["Nginx", "monta e mostra as páginas"]),
               arrow(532, 100, 624, 100, BLUE, "2. pede os dados"),
               arrow(624, 132, 532, 132, GRAY, "3. devolve", dy=18, dash=True),
               container(630, 56, 200, 116, "banco", ["banco de dados", "guarda produtos e pedidos"]),
               T(421, 205, "container 1", 12, MUTED, 700), T(730, 205, "container 2", 12, MUTED, 700),
               T(578, 226, "Sem um caminho entre os dois containers, a loja abre… mas sem nenhum produto.", 13.5, MUTED,
                 italic=True))


def porta():
    """Retomada: o -p abre uma porta do computador para dentro do container."""
    return svg(856, 226,
               browser(26, 62, 186, 104, "localhost:8080", "no computador da equipe"),
               host(306, 14, 524, 200),
               arrow(220, 114, 293, 114, BLUE, "pedido", dy=18),
               door(306, 114, "porta 8080"),
               arrow(319, 114, 560, 114, ORANGE, "-p 8080:80", mono=True),
               T(439, 134, "o Docker encaminha para dentro", 12.5, MUTED),
               container(568, 58, 222, 112, "site", ["Nginx", "escutando na porta 80"]),
               T(679, 194, "container", 12, MUTED, 700))


def ideia_ruim():
    """Publicar o banco com -p: funciona, mas qualquer um chega nele."""
    return svg(856, 268,
               host(330, 12, 500, 246),
               person(88, 84, "Clientes", BLUE), person(88, 200, "Invasor", RED),
               arrow(122, 84, 317, 84, BLUE, "acessam o site", dy=18), door(330, 84, "porta 8080"),
               arrow(343, 84, 512, 84, BLUE, "-p 8080:80", mono=True),
               container(520, 42, 222, 84, "site", ["Nginx · porta 80"]),
               arrow(122, 200, 317, 200, RED, "também consegue entrar!", dy=18), door(330, 200, "porta 5432", RED),
               arrow(343, 200, 512, 200, RED, "-p 5432:5432", mono=True),
               container(520, 158, 222, 84, "banco", ["dados dos clientes"], RED),
               badge(742, 158, "warn"))


def ideia_boa():
    """Rede privada: só o site tem porta; o banco só é visto por quem está na rede."""
    return svg(856, 268,
               host(330, 12, 500, 246),
               net(486, 50, 326, 196, "rede-loja"),
               person(88, 104, "Clientes", BLUE), person(88, 204, "Invasor", RED),
               arrow(122, 104, 317, 104, BLUE, "acessam o site", dy=18), door(330, 104, "porta 8080"),
               arrow(343, 104, 518, 104, BLUE, "-p 8080:80", mono=True, lx=414),
               container(526, 72, 200, 64, "site", ["Nginx · porta 80"]),
               arrow(626, 139, 626, 170, GREEN), T(638, 159, "chama pelo nome: banco", 12.5, "#167542", 700, "start"),
               container(526, 173, 200, 62, "banco", ["dados dos clientes"], GREEN),
               f'<line x1="122" y1="204" x2="316" y2="204" stroke="{RED}" stroke-width="2.5" stroke-dasharray="6 5"/>',
               badge(330, 204, "no"),
               T(219, 222, "sem porta, sem entrada", 12.5, "#b53030", 700))


def wifi():
    """Analogia: a rede Docker é como o Wi-Fi de casa."""
    def dev(x, y, w, label):
        return (f'<rect x="{x}" y="{y}" width="{w}" height="40" rx="8" fill="#fff" stroke="{BLUE}" stroke-width="2"/>'
                + T(x + w / 2, y + 25, label, 13.5, INK, 700))
    ln = lambda a, b, c, d, col=BLUE, dash="": (f'<line x1="{a}" y1="{b}" x2="{c}" y2="{d}" stroke="{col}" '
                                                f'stroke-width="2.5"{dash}/>')
    sem_fio = ' stroke-dasharray="3 6" stroke-linecap="round"'
    return svg(554, 292,
               '<polygon points="24,104 212,22 400,104" fill="#cfdcea"/>',
               f'<rect x="46" y="104" width="332" height="172" fill="#f5f8fb" stroke="{LINE}" stroke-width="2"/>',
               T(212, 82, "Wi-Fi da casa", 14, NAVY, 700),
               ln(150, 172, 292, 208, BLUE, sem_fio), ln(250, 172, 312, 196, BLUE, sem_fio), ln(180, 236, 290, 228, BLUE, sem_fio),
               dev(66, 132, 94, "Celular"), dev(184, 132, 80, "TV"), dev(66, 216, 114, "Impressora"),
               f'<rect x="290" y="196" width="88" height="52" rx="8" fill="{ORANGE}"/>',
               T(334, 219, "Roteador", 13.5, "#fff", 700), T(334, 236, "(única saída)", 11, "#fff"),
               ln(378, 222, 446, 222, ORANGE), cloud(494, 220),
               person(494, 66, "Vizinho", GRAY),
               f'<line x1="466" y1="78" x2="392" y2="118" stroke="{RED}" stroke-width="2.5" stroke-dasharray="6 5"/>',
               badge(385, 122, "no"))


def contatos():
    """Analogia do DNS: a lista de contatos do celular."""
    def row(x, y, w, nome, num, fg, sub, linecol, mono_name=False):
        return (f'<line x1="{x}" y1="{y+14}" x2="{x+w}" y2="{y+14}" stroke="{linecol}" stroke-width="1"/>'
                + T(x, y, nome, 15, fg, 700, "start", mono=mono_name)
                + T(x + w, y, num, 13, sub, 400, "end", mono=True))
    return svg(856, 222,
               f'<rect x="66" y="8" width="318" height="206" rx="18" fill="#fff" stroke="#9fb0c2" stroke-width="2"/>',
               T(88, 38, "CONTATOS DO CELULAR", 11.5, MUTED, 700, "start"),
               row(88, 72, 274, "Mãe", "(85) 9 8888-1234", INK, MUTED, "#e3eaf2"),
               row(88, 112, 274, "Pizzaria", "(85) 3333-0000", INK, MUTED, "#e3eaf2"),
               row(88, 152, 274, "João", "(85) 9 9777-4321", INK, MUTED, "#e3eaf2"),
               T(225, 196, "Você toca em “Mãe”, não decora o número.", 13, MUTED, italic=True),
               arrow(398, 111, 458, 111, ORANGE, "mesma ideia", dy=-12),
               f'<rect x="472" y="8" width="318" height="206" rx="12" fill="{NAVY}"/>',
               T(494, 38, "DNS DO DOCKER · REDE-LOJA", 11.5, "#f5a567", 700, "start"),
               row(494, 72, 274, "banco", "172.18.0.2", "#fff", "#b9cbe0", "#2a4b6b", True),
               row(494, 112, 274, "site", "172.18.0.3", "#fff", "#b9cbe0", "#2a4b6b", True),
               row(494, 152, 274, "visitante", "172.18.0.4", "#fff", "#b9cbe0", "#2a4b6b", True),
               T(631, 196, "Você escreve “banco”, não decora o IP.", 13, "#c4d2e0", italic=True))


def docker0():
    """Por baixo dos panos: o switch virtual docker0."""
    ln = lambda a, b, c, d, col=BLUE, w=3: f'<line x1="{a}" y1="{b}" x2="{c}" y2="{d}" stroke="{col}" stroke-width="{w}"/>'
    return svg(554, 300,
               host(8, 8, 436, 284),
               ln(112, 112, 112, 168), ln(322, 112, 322, 168), ln(217, 206, 217, 238, GRAY),
               container(38, 44, 148, 70, "c1", ["172.17.0.2"], mono_lines=True),
               container(248, 44, 148, 70, "c2", ["172.17.0.3"], mono_lines=True),
               T(122, 146, "cabo virtual (veth)", 12, MUTED, anchor="start", italic=True),
               f'<rect x="38" y="168" width="358" height="40" rx="8" fill="{NAVY}"/>',
               T(54, 193, "docker0", 14, "#fff", 700, "start", mono=True),
               T(382, 193, "switch virtual · 172.17.0.1", 12.5, "#c4d2e0", anchor="end"),
               f'<rect x="142" y="238" width="150" height="36" rx="6" fill="#fff" stroke="#9fb0c2" stroke-width="2"/>',
               T(217, 261, "placa de rede", 13, INK, 700),
               ln(292, 256, 462, 256, GRAY), cloud(500, 254))


def padrao_x_criada():
    """Comparação: rede padrão (sem nomes) x rede criada por você (com nomes)."""
    return svg(856, 232,
               net(16, 28, 400, 150, "bridge (rede padrão)", GRAY, "#f1f4f7"),
               container(40, 64, 132, 72, "c1", ["172.17.0.2"], GRAY, True),
               container(260, 64, 132, 72, "c2", ["172.17.0.3"], GRAY, True),
               arrow(178, 100, 254, 100, RED, "ping c2", dy=-18, mark="no", mono=True),
               caption(216, 214, "não acha pelo nome — só pelo IP", "no"),
               net(440, 28, 400, 150, "rede-loja (criada por você)"),
               container(464, 64, 132, 72, "site", ["172.18.0.3"], BLUE, True),
               container(684, 64, 132, 72, "banco", ["172.18.0.2"], BLUE, True),
               arrow(602, 100, 678, 100, GREEN, "ping banco", dy=-18, mark="ok", mono=True),
               f'<rect x="570" y="148" width="140" height="22" rx="11" fill="{NAVY}"/>',
               T(640, 163, "DNS 127.0.0.11", 11.5, "#fff", 700, mono=True),
               caption(640, 214, "acha pelo nome — o Docker anota os contatos", "ok"))


def isolamento():
    """Redes diferentes não se enxergam."""
    return svg(856, 236,
               net(16, 28, 480, 158, "rede-loja"),
               container(44, 68, 156, 80, "site", ["Nginx"]),
               container(304, 68, 156, 80, "banco", ["dados"]),
               arrow(206, 96, 298, 96, GREEN, "ping banco", dy=-18, mark="ok", mono=True),
               net(600, 28, 240, 158, "bridge (padrão)", GRAY, "#f1f4f7"),
               container(642, 68, 156, 80, "visitante", ["alpine"], GRAY),
               arrow(636, 124, 466, 124, RED, dash=True),
               badge(548, 124, "no"), T(548, 104, "ping banco", 12.5, "#b53030", 700, mono=True),
               T(548, 158, "parede entre", 12, MUTED, italic=True), T(548, 173, "as redes", 12, MUTED, italic=True),
               caption(428, 220, "bad address 'banco' — quem está em outra rede não enxerga o banco", "no"))


def duas_redes():
    """Depois do network connect: o container fica nas duas redes."""
    return svg(856, 240,
               net(16, 28, 632, 158, "rede-loja", BLUE, "#e7f1f9"),
               net(462, 46, 378, 158, "bridge (padrão)", GRAY, "#dfe5ec", 0.55),
               container(40, 76, 150, 80, "site", ["Nginx"]),
               container(256, 76, 150, 80, "banco", ["dados"]),
               container(480, 76, 150, 80, "visitante", ["alpine"], ORANGE),
               container(668, 82, 146, 68, "c1", ["alpine"], GRAY),
               arrow(196, 116, 250, 116, GREEN, w=2.5),
               arrow(474, 116, 412, 116, GREEN, mark="ok"),
               T(398, 174, "ping banco", 12.5, "#167542", 700, mono=True),
               caption(428, 228, "visitante agora está nas duas redes ao mesmo tempo — c1 continua de fora", "ok"))
