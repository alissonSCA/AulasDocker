"""Gerador de slides HTML -> PDF (16:9, 960x540) no visual da disciplina."""
import html, re

CSS = r"""
@page { size: 960px 540px; margin: 0; }
* { box-sizing: border-box; margin: 0; padding: 0; }
:root {
  --navy: #12304b; --navy2: #183c5c; --ink: #142c45; --muted: #5d6f82;
  --orange: #f07c2b; --blue: #2b7fb5; --card: #eef2f6; --line: #d9e1ea;
  --term: #0f1c2b; --termbar: #1a293a; --green: #1f9d55;
}
body { font-family: Carlito, Lato, sans-serif; color: var(--ink); }
.slide { width: 960px; height: 540px; position: relative; overflow: hidden;
  padding: 34px 52px 46px; page-break-after: always; background: #fff; }
.slide.dark { background: var(--navy); color: #fff; }
.kicker { font-size: 12.5px; font-weight: 700; letter-spacing: 2.6px; text-transform: uppercase;
  color: var(--blue); margin-bottom: 4px; }
.dark .kicker { color: var(--orange); }
h1 { font-family: Caladea, Georgia, serif; font-weight: 700; font-size: 32px; line-height: 1.12; }
h1.big { font-size: 46px; }
.intro { font-size: 16px; color: var(--muted); margin-top: 8px; line-height: 1.35; }
.dark .intro { color: #c4d2e0; }
.foot { position: absolute; left: 52px; right: 52px; bottom: 16px; font-size: 11px; color: #8a9aab;
  display: flex; justify-content: space-between; }
.dark .foot { color: #8fa6bd; }
.pill { position: absolute; top: 30px; right: 52px; background: var(--orange); color: #fff;
  font-size: 11px; font-weight: 700; letter-spacing: 1.6px; padding: 5px 14px; border-radius: 20px; }
code, .mono { font-family: "Liberation Mono", "DejaVu Sans Mono", monospace; }
code { background: #e3eaf2; border-radius: 4px; padding: 0 4px; font-size: 0.92em; color: #16324f; }
.dark code { background: #26496b; color: #e8f1fa; }
b { font-weight: 700; }
.body { margin-top: 18px; }
/* lists */
.list { list-style: none; display: flex; flex-direction: column; gap: 9px; }
.list li { background: var(--card); border-radius: 7px; padding: 10px 14px 10px 40px; font-size: 16px;
  position: relative; line-height: 1.3; }
.dark .list li { background: var(--navy2); }
.list li::before { content: ""; position: absolute; left: 14px; top: 50%; margin-top: -7px; width: 14px; height: 14px;
  border-radius: 50%; background: var(--blue); box-shadow: inset 0 0 0 4px #fff; }
.dark .list li::before { box-shadow: inset 0 0 0 4px var(--navy2); }
.list li.hl::before { background: var(--orange); }
/* cards */
.cards { display: grid; gap: 16px; margin-top: 22px; }
.card { background: var(--card); border-radius: 9px; padding: 16px 16px 16px; font-size: 14.5px; line-height: 1.35; }
.dark .card { background: var(--navy2); }
.card.hl { background: #fff; color: var(--ink); border: 2px solid var(--orange); }
.dark .card.hl { background: #fff; }
.card .num { width: 28px; height: 28px; border-radius: 50%; background: var(--blue); color: #fff; font-weight: 700;
  display: flex; align-items: center; justify-content: center; font-size: 13px; margin-bottom: 10px; }
.card.hl .num { background: var(--orange); }
.card h3 { font-size: 17px; margin-bottom: 6px; }
.card p { color: inherit; opacity: .92; }
/* table */
table { width: 100%; border-collapse: collapse; font-size: 14px; margin-top: 16px; }
th { background: var(--orange); color: #fff; text-align: left; padding: 7px 10px; font-size: 12.5px; letter-spacing: .4px; }
td { padding: 7px 10px; border-bottom: 1px solid var(--line); vertical-align: top; line-height: 1.3; }
tr:nth-child(even) td { background: #f5f8fb; }
.dark td { border-bottom-color: #2a4b6b; }
.dark tr:nth-child(even) td { background: #163756; }
td:first-child { font-weight: 700; }
/* terminal / file */
.term { background: var(--term); border-radius: 9px; overflow: hidden; border: 1px solid #22364b; }
.term .bar { background: var(--termbar); height: 24px; display: flex; align-items: center; padding: 0 10px; position: relative; }
.term .bar i { width: 10px; height: 10px; border-radius: 50%; margin-right: 6px; display: inline-block; }
.term .bar span { position: absolute; left: 0; right: 0; text-align: center; font-family: "Liberation Mono", monospace;
  font-size: 10.5px; color: #8296ab; }
.term pre { font-family: "Liberation Mono", monospace; font-size: 13px; line-height: 1.5; color: #e6edf3;
  padding: 10px 14px 12px; white-space: pre-wrap; word-break: break-word; }
.term .p { color: var(--orange); font-weight: 700; }
.term .c { color: #8ab8e0; }
.term .k { color: #7f93a8; font-style: italic; }
.term .ok { color: #7ee2a8; }
.row { display: flex; gap: 22px; align-items: flex-start; }
.side { flex: 0 0 280px; display: flex; flex-direction: column; gap: 9px; }
.side .s { background: var(--card); border-radius: 7px; padding: 9px 12px 9px 34px; font-size: 14.5px; position: relative; line-height: 1.3; }
.dark .side .s { background: var(--navy2); }
.side .s::before { content: ""; position: absolute; left: 12px; top: 13px; width: 12px; height: 12px; border-radius: 50%;
  background: var(--blue); box-shadow: inset 0 0 0 3px #fff; }
.dark .side .s::before { box-shadow: inset 0 0 0 3px var(--navy2); }
.note { font-size: 13.5px; color: var(--muted); margin-top: 12px; font-style: italic; text-align: center; }
.dark .note { color: #b4c6d8; }
/* quiz */
.quiz { display: grid; grid-template-columns: 1fr 1fr; gap: 22px; margin-top: 34px; }
.quiz div { background: #fff; color: var(--ink); border-radius: 10px; padding: 22px; text-align: center; font-size: 18px; font-weight: 700; }
.quiz div em { display: flex; margin: 0 auto 10px; width: 32px; height: 32px; border-radius: 50%; background: var(--blue);
  color: #fff; align-items: center; justify-content: center; font-style: normal; font-size: 14px; }
.quiz div:nth-child(2) em { background: var(--orange); }
/* cover / section / quote */
.badge { width: 58px; height: 58px; border-radius: 50%; background: var(--blue); display: flex; align-items: center;
  justify-content: center; font-size: 26px; margin-bottom: 26px; }
.cover h1 { font-size: 50px; margin: 6px 0 8px; }
.cover .sub { font-size: 20px; color: #c4d2e0; margin-bottom: 22px; }
.cover .who { font-size: 13px; color: #9fb3c7; margin-top: 18px; }
.section .label { font-family: Caladea, serif; font-weight: 700; color: var(--orange); font-size: 64px; line-height: 1; margin: 70px 0 14px; }
.section h1 { font-size: 40px; }
.tags { margin-top: 18px; display: flex; gap: 8px; }
.tags span { background: var(--orange); color: #fff; font-size: 11.5px; font-weight: 700; padding: 4px 12px; border-radius: 14px; }
.quote { text-align: center; padding-top: 70px; }
.quote .ic { width: 52px; height: 52px; border-radius: 50%; background: var(--orange); color: #fff; font-size: 24px; font-weight: 700;
  display: flex; align-items: center; justify-content: center; margin: 0 auto 18px; }
.quote .q { font-family: Caladea, serif; font-style: italic; font-weight: 700; font-size: 30px; line-height: 1.25; max-width: 760px; margin: 10px auto 16px; }
.quote .s { font-size: 16px; color: #b4c6d8; max-width: 720px; margin: 0 auto; }
.slide.light.quote .s { color: var(--muted); }
/* activity steps */
.steps { margin-top: 14px; display: flex; flex-direction: column; gap: 9px; }
.step { display: grid; grid-template-columns: 30px 1fr 300px; gap: 12px; background: var(--card); border-radius: 8px; padding: 10px 12px; align-items: start; }
.step .n { width: 26px; height: 26px; border-radius: 50%; background: var(--orange); color: #fff; font-weight: 700; font-size: 13px;
  display: flex; align-items: center; justify-content: center; }
.step .do { font-size: 14.5px; line-height: 1.32; }
.step .do pre { margin-top: 6px; background: var(--term); color: #e6edf3; border-radius: 6px; padding: 6px 9px; font-size: 11.8px;
  line-height: 1.42; font-family: "Liberation Mono", monospace; white-space: pre-wrap; word-break: break-word; }
.step .do pre .p { color: var(--orange); font-weight: 700; }
.step .do pre .k { color: #7f93a8; font-style: italic; }
.step .exp { background: #e5f5ec; border-left: 4px solid var(--green); border-radius: 6px; padding: 7px 10px; font-size: 13.5px; line-height: 1.32; }
.step .exp .t { font-size: 10.5px; font-weight: 700; letter-spacing: 1.4px; color: var(--green); display: block; margin-bottom: 2px; }
.step .exp code { background: #cfeadb; }
.panel { background: var(--card); border-radius: 9px; padding: 14px 16px; }
.panel .lab { font-size: 11px; font-weight: 700; letter-spacing: 1.8px; color: var(--orange); margin: 10px 0 3px; }
.panel .lab:first-child { margin-top: 0; }
.panel p { font-size: 14.5px; line-height: 1.33; }
.olist { list-style: none; counter-reset: s; display: flex; flex-direction: column; gap: 8px; }
.olist li { counter-increment: s; position: relative; padding-left: 38px; font-size: 15px; line-height: 1.33; min-height: 26px; }
.olist li::before { content: counter(s); position: absolute; left: 0; top: -1px; width: 26px; height: 26px; border-radius: 50%;
  background: var(--orange); color: #fff; font-weight: 700; font-size: 13px; display: flex; align-items: center; justify-content: center; }

/* figuras (SVG) */
.fig { margin-top: 16px; }
.fig svg { display: block; width: 100%; height: auto; }
.figrow { display: flex; gap: 22px; align-items: center; margin-top: 16px; }
.figrow .fig { margin-top: 0; flex: 1; min-width: 0; }
.slide.figs { display: flex; flex-direction: column; }
.figs .figwrap { flex: 1; min-height: 0; display: flex; flex-direction: column; justify-content: center; padding-bottom: 8px; }
.figs .figwrap > .fig:first-child, .figs .figwrap > .figrow:first-child { margin-top: 8px; }
.side.below { flex: none; flex-direction: row; gap: 12px; margin-top: 14px; }
.side.below .s { flex: 1; }
/* anatomia de comando */
.cmd { margin-top: 16px; background: var(--term); border: 1px solid #22364b; border-radius: 9px; padding: 13px 18px 12px;
  font-family: "Liberation Mono", monospace; font-size: 19px; color: #fff; display: flex; flex-wrap: wrap; gap: 8px 14px; }
.cmd .dl { color: var(--orange); font-weight: 700; }
.cmd span.t { border-bottom: 4px solid var(--c); padding-bottom: 3px; white-space: nowrap; }
.parts { display: grid; gap: 10px; margin-top: 12px; }
.part { background: var(--card); border-radius: 8px; border-top: 4px solid var(--c); padding: 8px 12px 9px; font-size: 14px; line-height: 1.3; }
.part .t { font-family: "Liberation Mono", monospace; font-weight: 700; font-size: 14px; color: var(--ct); display: block; margin-bottom: 3px; }
.anat-out { margin-top: 12px; }
.anat-out .term pre { font-size: 12px; line-height: 1.42; padding: 8px 12px 9px; }
.anat-out .side .s { font-size: 13.5px; padding-top: 7px; padding-bottom: 7px; }
.anat-out .side .s::before { top: 10px; }
"""


def md(t):
    """Escapa e aplica `code` e **negrito**."""
    t = html.escape(t)
    t = re.sub(r"`([^`]+)`", r"<code>\1</code>", t)
    t = re.sub(r"\*\*([^*]+)\*\*", r"<b>\1</b>", t)
    return t


def _hl_line(l, kind):
    e = html.escape(l)
    if kind == "term":
        if l.startswith("$ "):
            cmd = e[2:]
            m = re.search(r"\s(#.*)$", cmd)
            if m:
                cmd = cmd[: m.start()] + f' <span class="k">{m.group(1)}</span>'
            return f'<span class="p">$</span> <span class="c">{cmd}</span>'
        if l.lstrip().startswith("#"):
            return f'<span class="k">{e}</span>'
        if l.startswith("✔") or l.startswith("OK"):
            return f'<span class="ok">{e}</span>'
        return e
    # file
    m = re.search(r"(^|\s)(#.*)$", e)
    if m:
        return e[: m.start(2)] + f'<span class="k">{m.group(2)}</span>'
    return e


def block(lines, title="equipe@linux: ~", kind="term", size=None):
    body = "\n".join(_hl_line(l, kind) for l in lines)
    st = f' style="font-size:{size}px"' if size else ""
    return (f'<div class="term"><div class="bar"><i style="background:#ff5f57"></i><i style="background:#febc2e"></i>'
            f'<i style="background:#28c840"></i><span>{html.escape(title)}</span></div><pre{st}>{body}</pre></div>')


class Deck:
    def __init__(self, name, footer):
        self.name, self.footer, self.slides = name, footer, []

    def _add(self, inner, dark=False, extra=""):
        self.slides.append((inner, dark, extra))

    # ---- tipos de slide ----
    def cover(self, kicker, title, sub, term, icon="🐳"):
        inner = (f'<div class="badge">{icon}</div><div class="kicker">{md(kicker)}</div><h1>{md(title)}</h1>'
                 f'<div class="sub">{md(sub)}</div><div style="width:640px">{block(term)}</div>'
                 f'<div class="who">Prof. Alisson Alencar · Docker &amp; Linux</div>')
        self._add(inner, True, "cover")

    def head(self, kicker, title, intro=None, pill=None):
        h = f'<div class="kicker">{md(kicker)}</div><h1>{md(title)}</h1>'
        if intro:
            h += f'<div class="intro">{md(intro)}</div>'
        if pill:
            h += f'<div class="pill">{md(pill)}</div>'
        return h

    def bullets(self, kicker, title, items, intro=None, dark=False, note=None, hl=()):
        lis = "".join(f'<li class="{"hl" if i in hl else ""}">{md(x)}</li>' for i, x in enumerate(items))
        inner = self.head(kicker, title, intro) + f'<div class="body"><ul class="list">{lis}</ul></div>'
        if note:
            inner += f'<div class="note">{md(note)}</div>'
        self._add(inner, dark)

    def cards(self, kicker, title, cards, intro=None, dark=False, note=None, hl=None):
        n = len(cards)
        cs = "".join(
            f'<div class="card{" hl" if hl == i else ""}"><div class="num">{i+1}</div><h3>{md(h)}</h3><p>{md(p)}</p></div>'
            for i, (h, p) in enumerate(cards))
        inner = self.head(kicker, title, intro) + f'<div class="cards" style="grid-template-columns:repeat({n},1fr)">{cs}</div>'
        if note:
            inner += f'<div class="note">{md(note)}</div>'
        self._add(inner, dark)

    def table(self, kicker, title, headers, rows, intro=None, note=None, dark=False, size=None, widths=None):
        st = f' style="font-size:{size}px"' if size else ""
        cols = ""
        if widths:
            cols = "<colgroup>" + "".join(f'<col style="width:{w}%">' for w in widths) + "</colgroup>"
        th = "".join(f"<th>{md(h)}</th>" for h in headers)
        tr = "".join("<tr>" + "".join(f"<td>{md(c)}</td>" for c in r) + "</tr>" for r in rows)
        inner = self.head(kicker, title, intro) + f"<table{st}>{cols}<tr>{th}</tr>{tr}</table>"
        if note:
            inner += f'<div class="note">{md(note)}</div>'
        self._add(inner, dark)

    def code(self, kicker, title, lines, side=None, intro=None, btitle="equipe@linux: ~", kind="term",
             note=None, dark=False, size=None, pill=None):
        sd = ""
        if side:
            sd = '<div class="side">' + "".join(f'<div class="s">{md(s)}</div>' for s in side) + "</div>"
        inner = (self.head(kicker, title, intro, pill) +
                 f'<div class="body row"><div style="flex:1;min-width:0">{block(lines, btitle, kind, size)}</div>{sd}</div>')
        if note:
            inner += f'<div class="note">{md(note)}</div>'
        self._add(inner, dark)

    def twocode(self, kicker, title, a, b, intro=None, note=None, dark=False, size=None):
        (ta, la, ka), (tb, lb, kb) = a, b
        inner = (self.head(kicker, title, intro) +
                 f'<div class="body row"><div style="flex:1;min-width:0">{block(la, ta, ka, size)}</div>'
                 f'<div style="flex:1;min-width:0">{block(lb, tb, kb, size)}</div></div>')
        if note:
            inner += f'<div class="note">{md(note)}</div>'
        self._add(inner, dark)

    def figure(self, kicker, title, svg, intro=None, side=None, note=None, dark=False, pill=None, below=None):
        """Slide com uma ilustração SVG (texto pronto). `side` = tópicos ao lado; `below` = tópicos embaixo."""
        tops = lambda xs, cls: f'<div class="{cls}">' + "".join(f'<div class="s">{md(x)}</div>' for x in xs) + "</div>"
        if side:
            body = f'<div class="figrow"><div class="fig">{svg}</div>{tops(side, "side")}</div>'
        else:
            body = f'<div class="fig">{svg}</div>'
        if below:
            body += tops(below, "side below")
        if note:
            body += f'<div class="note">{md(note)}</div>'
        self._add(self.head(kicker, title, intro, pill) + f'<div class="figwrap">{body}</div>', dark, "figs")

    ANAT = [("#f07c2b", "#b4530e"), ("#2b7fb5", "#1d5f8c"), ("#1f9d55", "#167542"),
            ("#9a6bd6", "#6a3fa8"), ("#e0558f", "#a82c5e"), ("#19a3a5", "#0e6f71")]

    def anatomy(self, kicker, title, parts, intro=None, out=None, side=None, note=None, cols=None, pill=None,
                otitle="o que aparece na tela"):
        """Comando 'desmontado': parts = [(pedaço, explicação)]; out = linhas de terminal; side = tópicos."""
        cmd, cards = '<span class="dl">$</span>', ""
        for i, (tok, exp) in enumerate(parts):
            c, ct = self.ANAT[i % len(self.ANAT)]
            cmd += f'<span class="t" style="--c:{c}">{html.escape(tok)}</span>'
            cards += f'<div class="part" style="--c:{c};--ct:{ct}"><span class="t">{html.escape(tok)}</span>{md(exp)}</div>'
        n = cols or (len(parts) if len(parts) <= 4 else 3)
        inner = (self.head(kicker, title, intro, pill) + f'<div class="cmd">{cmd}</div>'
                 f'<div class="parts" style="grid-template-columns:repeat({n},1fr)">{cards}</div>')
        if out or side:
            sd = ""
            if side:
                sd = '<div class="side">' + "".join(f'<div class="s">{md(s)}</div>' for s in side) + "</div>"
            tb = f'<div style="flex:1;min-width:0">{block(out, otitle)}</div>' if out else ""
            inner += f'<div class="row anat-out">{tb}{sd}</div>'
        if note:
            inner += f'<div class="note">{md(note)}</div>'
        self._add(inner)

    def quiz(self, title, question, a, b):
        inner = (self.head("Pense antes de ver", title, question) +
                 f'<div class="quiz"><div><em>A</em>{md(a)}</div><div><em>B</em>{md(b)}</div></div>'
                 '<div class="note">Discuta com a equipe antes de ver o próximo slide.</div>')
        self._add(inner, True)

    def quote(self, icon, kicker, q, sub="", dark=True):
        inner = (f'<div class="ic">{html.escape(icon)}</div><div class="kicker" style="text-align:center">{md(kicker)}</div>'
                 f'<div class="q">“{md(q)}”</div><div class="s">{md(sub)}</div>')
        self._add(inner, dark, "quote")

    def section(self, label, title, sub, tags=()):
        tg = "".join(f"<span>{md(t)}</span>" for t in tags)
        inner = (f'<div class="label">{md(label)}</div><h1>{md(title)}</h1><div class="intro" style="font-size:18px">{md(sub)}</div>'
                 f'<div class="tags">{tg}</div>')
        self._add(inner, True, "section")

    def activity(self, name, title, objetivo, items, panel, intro=None):
        """Slide de abertura de atividade: objetivo + lista + painel lateral [(rótulo, texto)]."""
        lis = "".join(f"<li>{md(x)}</li>" for x in items)
        pn = "".join(f'<div class="lab">{md(l.upper())}</div><p>{md(t)}</p>' for l, t in panel)
        inner = (self.head(f"Atividade · {name}", title, objetivo, pill="ATIVIDADE") +
                 f'<div class="body row"><div style="flex:1"><ol class="olist">{lis}</ol></div>'
                 f'<div class="panel" style="flex:0 0 300px">{pn}</div></div>')
        self._add(inner)

    def steps(self, name, title, steps, start=1, intro=None, size=None):
        """steps: lista de (texto, linhas_de_comando|None, resultado_esperado)."""
        out = []
        for i, (txt, cmd, exp) in enumerate(steps):
            pre = ""
            if cmd:
                pre = "<pre>" + "\n".join(_hl_line(c, "term") for c in cmd) + "</pre>"
            out.append(f'<div class="step"><div class="n">{start+i}</div><div class="do">{md(txt)}{pre}</div>'
                       f'<div class="exp"><span class="t">✅ RESULTADO ESPERADO</span>{md(exp)}</div></div>')
        st = f' style="zoom:{size}"' if size else ""
        inner = self.head(f"Atividade · {name}", title, intro, pill="ATIVIDADE") + f'<div class="steps"{st}>{"".join(out)}</div>'
        self._add(inner)

    def end(self, title, sub, items):
        lis = "".join(f"<li>{md(x)}</li>" for x in items)
        inner = (f'<div class="quote" style="text-align:left;padding-top:60px"><div class="ic" style="margin:0 0 18px">?</div></div>'
                 f'<h1 class="big">{md(title)}</h1><div class="intro" style="font-size:17px;margin-bottom:18px">{md(sub)}</div>'
                 f'<ul class="list" style="max-width:560px">{lis}</ul>')
        self._add(inner, True)

    # ---- saída ----
    def html(self):
        parts = []
        total = len(self.slides)
        for i, (inner, dark, extra) in enumerate(self.slides, 1):
            cls = f'slide {"dark" if dark else "light"} {extra}'
            parts.append(f'<section class="{cls}">{inner}<div class="foot"><span>{html.escape(self.footer)}</span>'
                         f'<span>{i}</span></div></section>')
        return (f'<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><title>{html.escape(self.name)}</title>'
                f'<style>{CSS}</style></head><body>{"".join(parts)}</body></html>')
