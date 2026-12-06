#!/usr/bin/env python3
"""Build news-image-20261205: assemble the front page (HTML+CSS), render it
headless with Playwright+Chromium at 1024x1024, write entry.png.
All text and scenes are written fresh in this session; see src/data.py and src/scenes.py.
"""
import base64
import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE  # build-v1: entry.png, page.html, assets/ live here
ASSETS = ROOT / "assets"
sys.path.insert(0, str(HERE / "src"))

from data import LEADS, PANELS, ALSO, DATE_CHECK, NUMBERS, PINS  # noqa: E402
from scenes import scene  # noqa: E402

INK = "#141210"
PAPER = "#f4efe4"
CRIMSON = "#b8231e"
COBALT = "#1b4d7a"
GOLD = "#c69128"
EMERALD = "#1e6b45"

BADGE_STYLE = {
    "OFFICIAL": f"background:{COBALT};color:#fff",
    "CONFIRMED": f"background:{EMERALD};color:#fff",
    "REPORTED": f"background:{GOLD};color:#141210",
    "CLAIM": f"background:{CRIMSON};color:#fff",
}


def b64(path):
    return base64.b64encode(Path(path).read_bytes()).decode()


def font_css():
    out = []
    for fam, fname, wmin, wmax in [
        ("Playfair", "playfair-sub.woff2", 400, 900),
        ("Oswald", "oswald-sub.woff2", 400, 700),
        ("Franklin", "franklin-sub.woff2", 100, 900),
    ]:
        out.append(
            "@font-face{font-family:'%s';src:url(data:font/woff2;base64,%s) format('woff2');"
            "font-weight:%d %d;font-style:normal;font-display:swap}"
            % (fam, b64(ASSETS / fname), wmin, wmax)
        )
    return "\n".join(out)


def map_svg():
    path = (ASSETS / "worldmap-path.txt").read_text().strip()
    # viewBox crops Antarctica: y 8..388 of the 500-tall projection.
    pins = []
    for n, lat, lon, dx, dy in PINS:
        x = (lon + 180) / 360 * 1000
        y = (90 - lat) / 180 * 500 - 8
        cx, cy = x + dx, y + dy
        if dx or dy:
            pins.append(
                f'<line x1="{x:.0f}" y1="{y:.0f}" x2="{cx:.0f}" y2="{cy:.0f}" '
                f'stroke="{INK}" stroke-width="1.5"/>'
                f'<circle cx="{x:.0f}" cy="{y:.0f}" r="3" fill="{INK}"/>'
            )
        pins.append(
            f'<circle cx="{cx:.0f}" cy="{cy:.0f}" r="11" fill="{CRIMSON}" '
            f'stroke="#fff" stroke-width="2"/>'
            f'<text x="{cx:.0f}" y="{cy + 4:.0f}" text-anchor="middle" '
            f'font-family="Oswald" font-weight="600" font-size="12" fill="#fff">{n}</text>'
        )
    return (
        f'<svg viewBox="0 8 1000 380" preserveAspectRatio="xMidYMid slice" '
        f'xmlns="http://www.w3.org/2000/svg" style="width:100%;height:100%;display:block">'
        f'<rect x="0" y="8" width="1000" height="380" fill="#dce8ee"/>'
        f'<path d="{path}" fill="#c8b98a" stroke="#f4efe4" stroke-width="1.5"/>'
        + "".join(pins)
        + "</svg>"
    )


def lead_card(s):
    return f"""
    <div class="lead">
      <div class="prow"><span class="num">{s['n']}</span><span class="kicker">{s['kicker']}</span>
      <span class="badge" style="{BADGE_STYLE[s['badge']]}">{s['badge']}</span></div>
      <div class="scene lead-scene">{scene(s['scene'])}<span class="stat">{s['stat']}</span></div>
      <div class="lhead">{s['head']}</div>
      <div class="lbody clamp2">{s['body']}</div>
      <div class="src">Source: {s['src']}</div>
    </div>"""


def panel_card(s):
    return f"""
    <div class="panel">
      <div class="prow"><span class="num">{s['n']}</span><span class="kicker">{s['kicker']}</span>
      <span class="badge" style="{BADGE_STYLE[s['badge']]}">{s['badge']}</span></div>
      <div class="scene">{scene(s['scene'])}<span class="stat">{s['stat']}</span></div>
      <div class="phead clamp2">{s['head']}</div>
      <div class="pbody clamp2">{s['body']}</div>
      <div class="src">{s['src']}</div>
    </div>"""


def also_list():
    cols = [[], []]
    for i, (n, text, src) in enumerate(ALSO):
        cols[i % 2].append(
            f'<li class="clamp1"><b>{n}.</b> {text} <span class="asrc">({src})</span></li>'
        )
    return ('<ul class="acol">' + "".join(cols[0]) + "</ul>"
            '<ul class="acol">' + "".join(cols[1]) + "</ul>")


def html():
    leads = "".join(lead_card(s) for s in LEADS)
    panels = "".join(panel_card(s) for s in PANELS)
    numbers = "".join(
        f'<div class="ncell"><div class="nval">{v}</div><div class="nlab">{lab}</div></div>'
        for v, lab in NUMBERS
    )
    datecheck = "".join(
        f'<li class="clamp1"><span class="dc-x">\u2715</span> {t} <b>\u2014 {d}</b></li>'
        for t, d in DATE_CHECK
    )
    return f"""<!DOCTYPE html><html><head><meta charset="utf-8"><style>
{font_css()}
*{{margin:0;padding:0;box-sizing:border-box}}
body{{background:#fff;font-family:Franklin, sans-serif;color:{INK}}}
.page{{width:1024px;height:1024px;background:{PAPER};padding:10px 12px 8px;display:flex;flex-direction:column}}
.topstrip{{height:22px;display:flex;justify-content:space-between;align-items:center;
  font-family:Oswald;font-weight:600;font-size:11px;letter-spacing:2.5px;
  border-bottom:2.5px solid {INK};padding-bottom:4px;margin-bottom:6px}}
.masthead{{height:60px;display:flex;align-items:center;justify-content:center;
  font-family:Playfair;font-weight:900;font-size:50px;letter-spacing:1px;line-height:1}}
.subhead{{height:24px;display:flex;align-items:center;justify-content:center;
  font-family:Playfair;font-style:italic;font-weight:700;font-size:14.5px;color:{CRIMSON};margin-bottom:6px}}
.numbers{{height:38px;display:flex;border-top:1.5px solid {INK};border-bottom:1.5px solid {INK};margin-bottom:6px}}
.ncell{{flex:1;display:flex;flex-direction:column;align-items:center;justify-content:center;border-right:1px solid #c9bfa5}}
.ncell:last-child{{border-right:none}}
.nval{{font-family:Oswald;font-weight:600;font-size:18px;line-height:1}}
.nlab{{font-family:Franklin;font-weight:700;font-size:7.5px;letter-spacing:0.4px;color:#5c5344;margin-top:2px;text-align:center}}
.leads{{height:176px;display:grid;grid-template-columns:1fr 1fr 1fr;gap:8px;margin-bottom:6px}}
.lead,.panel{{border:1px solid #b9ad8e;background:#fbf7ec;padding:5px 7px 4px;display:flex;flex-direction:column;overflow:hidden}}
.prow{{display:flex;align-items:center;gap:5px;height:13px;margin-bottom:3px}}
.num{{width:14px;height:14px;border-radius:50%;background:{INK};color:#fff;font-family:Oswald;font-weight:600;font-size:9.5px;display:flex;align-items:center;justify-content:center;flex:none}}
.kicker{{font-family:Oswald;font-weight:600;font-size:9.5px;letter-spacing:0.8px;flex:1;white-space:nowrap;overflow:hidden}}
.badge{{font-family:Oswald;font-weight:600;font-size:8px;letter-spacing:0.6px;padding:1px 4px;flex:none}}
.scene{{position:relative;overflow:hidden;border:1px solid #b9ad8e}}
.scene svg{{width:100%;height:100%;display:block}}
.lead-scene{{height:80px;flex:none}}
.panel .scene{{height:36px;flex:none}}
.stat{{position:absolute;right:3px;bottom:3px;background:rgba(20,18,16,0.88);color:#fff;
  font-family:Oswald;font-weight:600;font-size:9px;letter-spacing:0.5px;padding:1px 5px}}
.lhead{{font-family:Playfair;font-weight:900;font-size:15px;line-height:1.15;margin-top:4px}}
.lbody{{font-size:11.5px;line-height:1.25;margin-top:2px;flex:1}}
.panels{{height:384px;display:grid;grid-template-columns:repeat(4,1fr);grid-template-rows:repeat(3,1fr);gap:6px;margin-bottom:6px}}
.phead{{font-family:Oswald;font-weight:600;font-size:11px;line-height:1.15;margin-top:3px;white-space:nowrap}}
.pbody{{font-size:11px;line-height:1.2;margin-top:1px;flex:1}}
.src{{font-size:8.5px;color:#6b5f4a;margin-top:2px}}
.bottom{{flex:1;display:flex;gap:8px;min-height:0}}
.also-col{{width:648px;flex:none;display:flex;flex-direction:column}}
.bar{{background:{INK};color:#fff;font-family:Oswald;font-weight:600;font-size:12px;letter-spacing:1.2px;padding:2px 8px;height:19px;display:flex;align-items:center}}
.also-wrap{{display:flex;gap:14px;padding:4px 2px 2px;flex:1}}
.acol{{list-style:none;flex:1;min-width:0}}
.acol li{{font-size:11px;line-height:12.5px;padding:1.5px 0;white-space:nowrap}}
.acol li b{{font-family:Oswald;font-weight:600}}
.asrc{{color:#6b5f4a;font-size:9.5px}}
.sentence{{display:none}}
.regions{{font-family:Oswald;font-weight:500;font-size:9px;letter-spacing:0.8px;color:#5c5344;
  border-top:1px solid #c9bfa5;margin-top:4px;padding-top:3px;white-space:nowrap}}
.right-col{{flex:1;display:flex;flex-direction:column;min-width:0}}
.mapbox{{height:128px;flex:none;border:1px solid #b9ad8e;margin-top:4px;overflow:hidden}}
.dcbar{{background:{CRIMSON};margin-top:6px}}
.dclist{{list-style:none;padding:3px 2px 0}}
.dclist li{{font-size:11px;line-height:12.5px;padding:1px 0;white-space:nowrap}}
.dc-x{{color:{CRIMSON};font-weight:700}}
.footer{{height:24px;border-top:2px solid {INK};margin-top:6px;display:flex;align-items:center;justify-content:space-between;
  font-size:8.5px;color:#5c5344}}
.footer b{{color:{INK}}}
.clamp1,.clamp2{{overflow:hidden}}
</style></head><body><div class="page">
  <div class="topstrip"><span>THE WORLD IN ONE DAY</span><span>40 STORIES &middot; 12 REGIONS &middot; 8 FIELDS &middot; ALL FROM FRIDAY 5 DECEMBER 2026</span></div>
  <div class="masthead">FRIDAY 5 DECEMBER 2026</div>
  <div class="subhead">Fujian tunnel fire kills 26 &middot; Fort Hood executes Nidal Hasan &middot; Reko Diq gunmen seize 30 hostages</div>
  <div class="numbers">{numbers}</div>
  <div class="leads">{leads}</div>
  <div class="panels">{panels}</div>
  <div class="bottom">
    <div class="also-col">
      <div class="bar">ALSO ON FRIDAY &mdash; 25 MORE DATED STORIES &middot; 12 REGIONS</div>
      <div class="also-wrap">{also_list()}</div>
      <div class="regions">REGIONS: CHINA &middot; USA &middot; PAKISTAN &middot; UKRAINE &middot; TUNISIA &middot; IRAN &middot; GAMBIA &middot; ZAMBIA &middot; SOUTH CHINA SEA &middot; EUROPE &middot; CALIFORNIA &middot; THE WORLD</div>
    </div>
    <div class="right-col">
      <div class="bar">WHERE IT HAPPENED</div>
      <div class="mapbox">{map_svg()}</div>
      <div class="bar dcbar">DATE CHECK &mdash; NOT 5 DECEMBER, LEFT OUT</div>
      <ul class="dclist">{datecheck}</ul>
    </div>
  </div>
  <div class="footer"><span><b>OFFICIAL</b> = the authority&rsquo;s own words &middot; <b>CONFIRMED</b> = 2+ outlets &middot; <b>REPORTED</b> = one outlet &middot; <b>CLAIM</b> = one side, unverified</span><span>Scenes are drawn illustrations, not photographs &middot; Times UTC</span></div>
</div></body></html>"""


def render(html_text, out_png):
    from playwright.sync_api import sync_playwright

    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page(viewport={"width": 1024, "height": 1024})
        page.set_content(html_text)
        page.wait_for_function("document.fonts.ready.then(() => true)")
        fonts_ok = page.evaluate(
            """() => ['16px "Playfair"','16px "Oswald"','16px "Franklin"']
               .map(f => document.fonts.check(f))"""
        )
        checks = page.evaluate(
            """() => {
            const bad = [];
            const linesOf = el => {
              const r = document.createRange(); r.selectNodeContents(el);
              const tops = [...r.getClientRects()].map(x => x.top).sort((a,b)=>a-b);
              let n = 0, last = -1e9;
              for (const t of tops) { if (t - last > 5) { n++; last = t; } }
              return n;
            };
            const pageEl = document.querySelector('.page');
            if (pageEl.scrollHeight > 1024) bad.push('page scrollHeight ' + pageEl.scrollHeight);
            // cards must not clip their content (overflow hidden hides it)
            document.querySelectorAll('.lead, .panel').forEach(el => {
              if (el.scrollHeight > el.clientHeight + 1)
                bad.push('CARD CLIPPED: ' + el.querySelector('.phead, .lhead').textContent.slice(0, 50));
            });
            // single-line items: exactly 1 rendered line, no horizontal overflow
            document.querySelectorAll('.acol li, .dclist li').forEach(el => {
              if (linesOf(el) !== 1) bad.push('WRAPS to ' + linesOf(el) + ' lines: ' + el.textContent.slice(0, 60));
              if (el.scrollWidth > el.clientWidth + 1) bad.push('TOO WIDE: ' + el.textContent.slice(0, 60));
            });
            // heads must be 1 line (nowrap), bodies at most 2 lines
            document.querySelectorAll('.phead, .lhead').forEach(el => {
              if (linesOf(el) !== 1) bad.push('HEAD 2 lines: ' + el.textContent.slice(0, 50));
            });
            document.querySelectorAll('.pbody, .lbody').forEach(el => {
              if (linesOf(el) > 2) bad.push('BODY 3 lines: ' + el.textContent.slice(0, 60));
            });
            // bottom columns must fit inside the page (no overflow past footer)
            document.querySelectorAll('.also-col, .right-col').forEach(el => {
              const r = el.getBoundingClientRect();
              if (r.bottom > 1004) bad.push('COLUMN overflows footer: bottom=' + Math.round(r.bottom));
            });
            return {bad};
          }"""
        )
        page.screenshot(path=str(out_png))
        browser.close()
    return fonts_ok, checks["bad"]


def main():
    out = ROOT / "entry.png"
    html_text = html()
    (ROOT / "page.html").write_text(html_text)
    fonts_ok, bad = render(html_text, out)
    print("fonts loaded (Playfair/Oswald/Franklin):", fonts_ok)
    if bad:
        print("FIT CHECK FAILURES:")
        for b in bad:
            print(" -", b)
    else:
        print("fit checks: OK (page fits 1024, no clamped text overflow)")
    from PIL import Image

    im = Image.open(out)
    print("entry.png:", out.stat().st_size, "bytes,", im.size, im.mode)
    # 300px preview for visual inspection
    prev = im.copy()
    prev.thumbnail((300, 300))
    prev.save(ROOT / "preview-300.png")
    print("preview-300.png written")


if __name__ == "__main__":
    main()
