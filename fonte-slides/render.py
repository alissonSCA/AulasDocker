import sys, importlib, pathlib
from playwright.sync_api import sync_playwright

OUT = pathlib.Path(__file__).parent / "out"
OUT.mkdir(exist_ok=True)

CHECK = """
() => {
  const res = [];
  document.querySelectorAll('section.slide').forEach((s, i) => {
    const r = s.getBoundingClientRect();
    const limit = r.bottom - 34;
    let worst = 0;
    s.querySelectorAll('*').forEach(e => {
      if (e.closest('.foot')) return;
      const b = e.getBoundingClientRect();
      if (b.height === 0) return;
      if (b.bottom - limit > worst) worst = b.bottom - limit;
      if (b.right - (r.right - 30) > worst) worst = b.right - (r.right - 30);
    });
    if (worst > 1) res.push([i + 1, Math.round(worst)]);
  });
  return res;
}
"""

def main(mods):
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": 960, "height": 540})
        for m in mods:
            mod = importlib.import_module(m)
            d = mod.build()
            h = OUT / f"{mod.FILE}.html"
            h.write_text(d.html(), encoding="utf-8")
            pg.goto(h.as_uri())
            pg.wait_for_timeout(300)
            ov = pg.evaluate(CHECK)
            pg.pdf(path=str(OUT / f"{mod.FILE}.pdf"), width="960px", height="540px", print_background=True)
            print(m, len(d.slides), "slides", "OVERFLOW:" if ov else "ok", ov or "")
        b.close()

if __name__ == "__main__":
    main(sys.argv[1:])
