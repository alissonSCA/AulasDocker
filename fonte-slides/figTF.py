"""Ilustrações (SVG) do deck do Trabalho Final: crontab, backup no Google Drive e restore.

Reaproveita os elementos visuais do deck da Semana 14 (fig14.py).
"""
from fig14 import (BLUE, GRAY, GREEN, INK, LINE, MUTED, NAVY, ORANGE, RED, T, arrow, badge, browser, cloud,
                   container, door, host, net, svg)

PURPLE = "#7c3aed"


def volume(cx, y, label, color=BLUE, w=118, h=58, sub=None):
    """Um volume: cilindro (como um HD) com o nome embaixo."""
    rx, ry = w / 2, 9
    out = (f'<path d="M{cx-rx} {y+ry} v{h-2*ry} a{rx} {ry} 0 0 0 {w} 0 v-{h-2*ry}" fill="#fff" stroke="{color}" stroke-width="2.5"/>'
           f'<ellipse cx="{cx}" cy="{y+ry}" rx="{rx}" ry="{ry}" fill="{color}" fill-opacity=".18" stroke="{color}" stroke-width="2.5"/>'
           + T(cx, y + h / 2 + 9, label, 12.5, INK, 700, mono=True))
    if sub:
        out += T(cx, y + h + 18, sub, 12, MUTED)
    return out


def arquivo(x, y, label, color=ORANGE, w=150, h=62, sub=None):
    """Um arquivo (folha com canto dobrado)."""
    d = 16
    out = (f'<path d="M{x} {y} h{w-d} l{d} {d} v{h-d} h-{w} z" fill="#fff" stroke="{color}" stroke-width="2.5"/>'
           f'<path d="M{x+w-d} {y} v{d} h{d}" fill="none" stroke="{color}" stroke-width="2.5"/>'
           + T(x + w / 2, y + h / 2 + 5, label, 12.5, INK, 700, mono=True))
    if sub:
        out += T(x + w / 2, y + h + 18, sub, 12, MUTED)
    return out


def drive(cx, cy, s=1.0, label="Google Drive"):
    """Ícone genérico de nuvem/drive (triângulo de três cores) com legenda."""
    a = 30 * s
    return (f'<polygon points="{cx},{cy-a} {cx+a},{cy+a*0.75} {cx-a},{cy+a*0.75}" fill="none" stroke="{GREEN}" stroke-width="{7*s}" stroke-linejoin="round"/>'
            f'<line x1="{cx-a}" y1="{cy+a*0.75}" x2="{cx+a}" y2="{cy+a*0.75}" stroke="{BLUE}" stroke-width="{7*s}" stroke-linecap="round"/>'
            f'<line x1="{cx}" y1="{cy-a}" x2="{cx+a}" y2="{cy+a*0.75}" stroke="#f5b400" stroke-width="{7*s}" stroke-linecap="round"/>'
            + T(cx, cy + a + 26, label, 13.5, INK, 700))


def relogio(cx, cy, r=34, h=3, m=30, color=NAVY):
    import math
    ah = math.radians((h % 12 + m / 60) * 30 - 90)
    am = math.radians(m * 6 - 90)
    return (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#fff" stroke="{color}" stroke-width="4"/>'
            + "".join(f'<line x1="{cx + (r-6)*math.cos(math.radians(i*30))}" y1="{cy + (r-6)*math.sin(math.radians(i*30))}" '
                      f'x2="{cx + (r-2)*math.cos(math.radians(i*30))}" y2="{cy + (r-2)*math.sin(math.radians(i*30))}" stroke="{color}" stroke-width="2"/>'
                      for i in range(12))
            + f'<line x1="{cx}" y1="{cy}" x2="{cx + r*0.5*math.cos(ah)}" y2="{cy + r*0.5*math.sin(ah)}" stroke="{color}" stroke-width="4" stroke-linecap="round"/>'
            + f'<line x1="{cx}" y1="{cy}" x2="{cx + r*0.78*math.cos(am)}" y2="{cy + r*0.78*math.sin(am)}" stroke="{ORANGE}" stroke-width="3" stroke-linecap="round"/>'
            + f'<circle cx="{cx}" cy="{cy}" r="3.5" fill="{color}"/>')


def caixa(x, y, w, h, titulo, linhas=(), cor=BLUE, tsize=14, lsize=12.5, mono=False):
    out = (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="#fff" stroke="{cor}" stroke-width="2.5"/>'
           f'<rect x="{x}" y="{y}" width="{w}" height="28" rx="10" fill="{cor}"/>'
           f'<rect x="{x}" y="{y+18}" width="{w}" height="10" fill="{cor}"/>'
           + T(x + w / 2, y + 19, titulo, tsize, "#fff", 700))
    for i, l in enumerate(linhas):
        out += T(x + w / 2, y + 50 + i * 18, l, lsize, INK, 400, mono=mono)
    return out


# --------------------------------------------------------------------------------------------

def missao():
    """O trabalho numa imagem: sistema no ar -> cron de madrugada -> backup -> Drive -> restore."""
    return svg(856, 270,
               container(10, 60, 160, 100, "sistema", ["web + db", "no ar"]),
               arrow(178, 110, 238, 110, GRAY),
               relogio(286, 108, 34), T(286, 166, "cron · 03:30", 13, INK, 700, mono=True),
               arrow(330, 110, 386, 110, GRAY),
               arquivo(394, 78, "backup.tar.gz", ORANGE, 160, 62, "banco + imagens + projeto"),
               arrow(562, 110, 640, 110, GREEN, "rclone", mono=True),
               drive(700, 102),
               f'<path d="M700 196 C 700 236, 90 236, 90 170" fill="none" stroke="{RED}" stroke-width="2.5" stroke-dasharray="6 5" marker-end="url(#seta-red)"/>',
               T(400, 262, "deu ruim?  restore.sh  →  tudo de volta", 13.5, "#b53030", 700))


def projetos():
    cards = [("🍥", "AnimeList", "listas, notas e resenhas", "8001", "#e4416f"),
             ("⚡", "Pokédex & Times", "times de 6 e batalhas", "8002", "#e3350d"),
             ("🎤", "Fã-clube Musical", "artistas, shows e votação", "8003", PURPLE),
             ("📒", "Álbum de Figurinhas", "pacotinhos e trocas", "8004", "#0f9d58"),
             ("🔮", "Gacha Quest", "invocações e Torre", "8005", "#1e3a8a")]
    out = []
    w, g = 158, 11
    for i, (em, nome, desc, porta, cor) in enumerate(cards):
        x = 4 + i * (w + g)
        out.append(f'<rect x="{x}" y="8" width="{w}" height="214" rx="14" fill="#fff" stroke="{cor}" stroke-width="2.5"/>'
                   f'<rect x="{x}" y="8" width="{w}" height="92" rx="14" fill="{cor}"/>'
                   f'<rect x="{x}" y="80" width="{w}" height="20" fill="{cor}"/>'
                   + T(x + w / 2, 68, em, 40, "#fff")
                   + T(x + w / 2, 128, nome, 14.5, INK, 700)
                   + T(x + w / 2, 150, desc, 12, MUTED)
                   + f'<rect x="{x + w/2 - 46}" y="174" width="92" height="26" rx="13" fill="{cor}" fill-opacity=".12"/>'
                   + T(x + w / 2, 192, f"porta {porta}", 12.5, cor, 700, mono=True))
    return svg(856, 230, *out)


def arquitetura():
    return svg(856, 300,
               browser(8, 92, 168, 100, "localhost:8001", "da equipe"),
               host(214, 10, 636, 282),
               arrow(184, 142, 202, 142, BLUE),
               door(214, 142, "8001"),
               net(262, 44, 568, 168, "animelist-net"),
               arrow(227, 142, 300, 142, BLUE),
               container(306, 84, 200, 104, "web", ["Django + Gunicorn", "porta 8000"]),
               arrow(514, 136, 600, 136, GREEN, "\"db\"", mono=True),
               container(606, 84, 200, 104, "db", ["PostgreSQL 16", "sem porta no host"], GREEN),
               f'<line x1="406" y1="190" x2="406" y2="226" stroke="{BLUE}" stroke-width="2" stroke-dasharray="4 4"/>',
               f'<line x1="706" y1="190" x2="706" y2="226" stroke="{GREEN}" stroke-width="2" stroke-dasharray="4 4"/>',
               volume(406, 226, "_media", BLUE, 150, 48),
               volume(706, 226, "_pgdata", GREEN, 150, 48),
               T(406, 288, "imagens enviadas", 12, MUTED), T(706, 288, "dados do banco", 12, MUTED))


def despertador():
    """Linha do tempo de um dia: o cron confere a cada minuto e dispara às 03:30."""
    x0, x1, y = 40, 816, 120
    larg = x1 - x0
    px = lambda h: x0 + larg * h / 24
    out = [f'<rect x="{x0}" y="{y-22}" width="{px(6)-x0}" height="44" rx="8" fill="{NAVY}" fill-opacity=".9"/>',
           f'<rect x="{px(6)}" y="{y-22}" width="{px(18)-px(6)}" height="44" fill="#fde7c8"/>',
           f'<rect x="{px(18)}" y="{y-22}" width="{x1-px(18)}" height="44" rx="8" fill="{NAVY}" fill-opacity=".9"/>',
           T(px(3), y + 5, "madrugada 🌙", 13.5, "#fff", 700), T(px(12), y + 5, "dia ☀️ (aulas, uso do sistema)", 13.5, "#8a5a00", 700),
           T(px(21), y + 5, "noite 🌙", 13.5, "#fff", 700)]
    for h in range(0, 25, 3):
        out.append(f'<line x1="{px(h)}" y1="{y+24}" x2="{px(h)}" y2="{y+32}" stroke="{MUTED}" stroke-width="2"/>'
                   + T(px(h), y + 48, f"{h:02d}h", 12, MUTED, 700, mono=True))
    xb = px(3.5)
    out.append(f'<line x1="{xb}" y1="{y-60}" x2="{xb}" y2="{y-24}" stroke="{ORANGE}" stroke-width="3" marker-end="url(#seta-orange)"/>')
    out.append(f'<rect x="{xb-86}" y="{y-94}" width="172" height="32" rx="16" fill="{ORANGE}"/>' + T(xb, y - 73, "03:30 · backup.sh", 13.5, "#fff", 700, mono=True))
    out.append(T(428, 212, "O cron acorda a cada minuto, lê a crontab e pergunta: \"é a hora de alguém?\"", 13.5, MUTED, italic=True))
    out.append(T(428, 234, "De madrugada ninguém está usando o sistema: o backup não atrapalha.", 13.5, MUTED, italic=True))
    return svg(856, 246, *out)


def tres_partes():
    return svg(856, 290,
               caixa(10, 10, 230, 104, "1 · Banco", ["pg_dump  →  banco.sql", "usuários, cadastros, votos"], GREEN),
               caixa(313, 10, 230, 104, "2 · Imagens", ["volume _media  →", "media.tar.gz"], BLUE),
               caixa(616, 10, 230, 104, "3 · Projeto", ["código, compose,", "Dockerfile e .env"], PURPLE),
               T(125, 138, "sem ele: sistema vazio", 12.5, "#b53030", 700),
               T(428, 138, "sem elas: imagens quebradas", 12.5, "#b53030", 700),
               T(731, 138, "sem ele: \"qual era a senha?\"", 12.5, "#b53030", 700),
               arrow(125, 150, 360, 212, GRAY), arrow(428, 150, 428, 204, GRAY), arrow(731, 150, 496, 212, GRAY),
               arquivo(318, 210, "backup_..._0330.tar.gz", ORANGE, 220, 56),
               T(428, 286, "um arquivo, com data e hora no nome", 12, MUTED))


def fluxo_backup():
    etapas = [("1", "Banco", "pg_dump", GREEN), ("2", "Imagens", "tar do volume", BLUE), ("3", "Projeto", "tar da pasta", PURPLE),
              ("4", "Pacote", "data + retenção", ORANGE), ("5", "Drive", "rclone copy", GREEN)]
    out = []
    w, g = 140, 34
    for i, (n, nome, cmd, cor) in enumerate(etapas):
        x = 8 + i * (w + g)
        out.append(f'<rect x="{x}" y="40" width="{w}" height="110" rx="12" fill="#fff" stroke="{cor}" stroke-width="2.5"/>'
                   f'<circle cx="{x + w/2}" cy="40" r="17" fill="{cor}"/>' + T(x + w / 2, 46, n, 16, "#fff", 700)
                   + T(x + w / 2, 92, nome, 17, INK, 700) + T(x + w / 2, 120, cmd, 12, MUTED, mono=True))
        if i < len(etapas) - 1:
            out.append(arrow(x + w + 4, 95, x + w + g - 4, 95, GRAY))
    out.append(T(428, 186, "Tudo num script só: ./scripts/backup.sh — que o cron chama de madrugada.", 14, MUTED, italic=True))
    return svg(856, 200, *out)


def regra321():
    return svg(856, 240,
               T(140, 30, "3 cópias", 22, ORANGE, 700), T(428, 30, "2 lugares diferentes", 22, ORANGE, 700),
               T(716, 30, "1 fora do local", 22, ORANGE, 700),
               container(40, 58, 200, 90, "dados no ar", ["volumes do Docker"]),
               volume(428, 70, "backups/", BLUE, 170, 62, "pasta no computador"),
               drive(716, 104, 1.0, "Google Drive"),
               badge(240, 58, "ok"), badge(513, 70, "ok"), badge(760, 72, "ok"),
               T(428, 220, "Se o disco do computador morrer, a cópia do Drive continua lá.", 14, MUTED, italic=True))


def drive_fluxo():
    return svg(856, 236,
               host(8, 20, 400, 196, "COMPUTADOR DA EQUIPE"),
               arquivo(34, 66, "backup.tar.gz", ORANGE, 160, 58),
               f'<rect x="234" y="60" width="150" height="72" rx="12" fill="{NAVY}"/>',
               T(309, 92, "rclone", 18, "#fff", 700, mono=True), T(309, 114, "remote: gdrive", 12, "#c4d2e0", mono=True),
               arrow(198, 96, 228, 96, GRAY),
               f'<rect x="234" y="150" width="150" height="40" rx="8" fill="#fff4e0" stroke="#f0b35a" stroke-width="2"/>',
               T(309, 175, "🔑 rclone.conf (token)", 12, "#8a5a00", 700),
               arrow(392, 96, 590, 96, GREEN, "HTTPS", mono=True, lx=490),
               cloud(490, 150, "Internet"),
               drive(660, 84, 1.05),
               f'<rect x="590" y="150" width="140" height="34" rx="8" fill="#e5f5ec" stroke="{GREEN}" stroke-width="2"/>',
               T(660, 172, "backups-animelist/", 12.5, "#167542", 700, mono=True),
               T(790, 98, "15 GB", 14, INK, 700, "start"), T(790, 116, "grátis", 12, MUTED, 400, "start"))


def desastre():
    return svg(856, 240,
               caixa(4, 30, 226, 150, "Antes", ["web Up · db healthy", "21 animes", "capas das equipes"], GREEN, lsize=13),
               arrow(238, 104, 310, 104, RED, "down -v", mono=True, dy=-12),
               caixa(318, 30, 220, 150, "Desastre", ["volumes apagados", "site fora do ar", "😱"], RED, lsize=13),
               arrow(546, 104, 618, 104, BLUE, "restore", mono=True, dy=-12),
               caixa(626, 30, 226, 150, "Depois", ["web Up · db healthy", "21 animes", "capas de volta ✔"], BLUE, lsize=13),
               T(428, 222, "O restore só vale se trouxer de volta os dados E as imagens.", 14, MUTED, italic=True))
