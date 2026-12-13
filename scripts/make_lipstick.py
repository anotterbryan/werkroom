#!/usr/bin/env python3
"""Build site/preview.html: the lipstick-mirror redesign of site/index.html.

The classic page stays the source; this script re-skins it (palette swap + theme CSS),
replaces the sidebar with tabs, and adds the new Home / Explore / League / Shop views,
two animated showpieces and the Misua tribute halo. Re-run after any index.html edit.
Spec: docs/superpowers/specs/2026-12-13-lipstick-redesign-design.md

    python3 scripts/make_lipstick.py            # site/index.html -> site/preview.html
    python3 scripts/make_lipstick.py SRC DEST
"""
import re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "site/index.html"
DEST = Path(sys.argv[2]) if len(sys.argv) > 2 else ROOT / "site/preview.html"
MIRROR = (ROOT / "site/mirror.svg").read_text(encoding="utf-8")

h = SRC.read_text(encoding="utf-8")

def sub(old, new, count=None, must=True):
    global h
    n = h.count(old)
    if must and n == 0: sys.exit(f"pattern not found: {old[:70]!r}")
    if count is not None and n != count: sys.exit(f"expected {count}x, found {n}x: {old[:70]!r}")
    h = h.replace(old, new)

# ---------- 1. palette: dark pageant-noir -> lipstick on white ----------
sub("--magenta:#e6007e; --gold:#f4b53f; --purple:#2a0e3a; --purple2:#3d1654;",
    "--magenta:#b3122e; --gold:#9c6b12; --purple:#fbeaf0; --purple2:#f6d6e1;", 1)
sub("--cream:#f7f0e6; --ink:#160320; --rose:#ff5cab; --mint:#74e0c8;",
    "--cream:#2a2226; --ink:#fffafb; --rose:#c42a44; --mint:#0f6e56; --lip:#b3122e; --blush:#fbeaf0; --line:#f0d4de;", 1)
sub("--shadow:0 18px 50px -12px rgba(0,0,0,.7);", "--shadow:0 10px 30px -14px rgba(120,20,45,.22);", 1)
sub("--disp:'Bodoni Moda',serif; --mono:'Space Mono',monospace;",
    "--disp:'Bodoni Moda',serif; --mono:'DM Sans',system-ui,sans-serif; --script:'Dancing Script',cursive;", 1)
for old, new in [("rgba(247,240,230,", "rgba(42,34,38,"),      # cream text -> ink
                 ("rgba(255,255,255,", "rgba(42,34,38,"),      # light washes on dark -> ink washes on light
                 ("rgba(244,181,63,", "rgba(179,18,46,"),      # gold hairlines -> lipstick
                 ("rgba(230,0,126,", "rgba(212,83,126,"),      # magenta tints -> pink
                 ("rgba(42,14,58,", "rgba(255,255,255,"), ("rgba(61,22,84,", "rgba(251,234,240,"),
                 ("rgba(22,3,32,", "rgba(255,255,255,"), ("rgba(18,3,28,", "rgba(255,255,255,"),
                 ("rgba(12,1,20,", "rgba(42,34,38,"), ("rgba(8,2,14,", "rgba(42,34,38,"),
                 ("background:#1a0526", "background:#fff7f9"), ("background:#0c0114", "background:#fff")]:
    sub(old, new, must=False)
h = re.sub(r"rgba\(0,0,0,\.(3|35)\)", "rgba(255,255,255,.95)", h)        # dark input/tab fills -> white
sub("family=Archivo+Black", "family=Archivo+Black&family=Dancing+Script:wght@600;700&family=DM+Sans:opsz,wght@9..40,400;9..40,500;9..40,700")
sub('<meta name="theme-color" content="#2a0e3a">', '<meta name="theme-color" content="#fffafb">', 1)

# ---------- 2. theme CSS (appended last so it wins) ----------
THEME = r"""
/* ================= LIPSTICK MIRROR THEME ================= */
body{background:#fffafb!important;color:#2a2226}
body::after{display:none}
aside,.topbar,.navscrim{display:none!important}
.app{display:block}
main{margin:0 auto;padding:26px 24px 110px;max-width:1120px}
.vtitle{font-family:var(--script);font-weight:700;color:var(--lip);font-size:clamp(34px,5vw,54px);line-height:1.05}
.vtitle em{color:#8e0e24;font-style:normal}
.vkicker{color:#993556;letter-spacing:3px}
.card{background:#fff;border:1px solid var(--line);box-shadow:var(--shadow)}
.card:hover{border-color:#e7b3c4}
.stat{color:var(--lip)}
th{color:#993556}
.bar{background:linear-gradient(90deg,#b3122e,#d4537e)}
button.tab,select,input[type=text],button.opt,.frtog,.sea-chip{color:#2a2226}
.st-WIN,.st-WINNER{background:#b3122e;color:#fff}
.st-HIGH{background:#9fe1cb;color:#04342c}
.st-SAFE{background:#f1ecee;color:#5a4a50}
.st-RUNNER-UP,.st-RUN{background:#f4c0d1;color:#72243e}
.st-TOP2{background:#f6d6e1;color:#72243e}
.st-GUEST,.st-IMM,.st-RTRN,.st-SAVE,.st-WDR,.st-SDADHH{background:#f6f3f4;color:#7a6a70}
.tooltip{color:#2a2226;background:#fff;border-color:var(--lip)}
#wr-curtain{display:none!important}
/* header + tabs */
.lp-top{position:sticky;top:0;z-index:30;background:rgba(255,250,251,.94);backdrop-filter:blur(8px);border-bottom:1px solid var(--line)}
.lp-top .in{max-width:1120px;margin:0 auto;padding:10px 24px;display:flex;align-items:center;gap:18px}
.lp-brand{font-family:var(--script);font-weight:700;font-size:32px;color:var(--lip);line-height:1;cursor:pointer;text-decoration:none}
.lp-tabs{display:flex;gap:4px;margin-left:auto;flex-wrap:wrap}
.lp-tabs a{padding:8px 14px;border-radius:999px;font-size:14px;color:#2a2226;cursor:pointer;font-weight:500}
.lp-tabs a:hover{background:var(--blush)}
.lp-tabs a.on{background:var(--lip);color:#fff}
.lp-bottom{display:none}
@media(max-width:860px){
  .lp-tabs{display:none}
  .lp-top .in{padding:10px 16px}
  main{padding:18px 16px 110px}
  .lp-bottom{display:grid;grid-template-columns:repeat(5,1fr);position:fixed;left:0;right:0;bottom:0;z-index:40;background:#fff;
    border-top:1px solid var(--line);padding-bottom:env(safe-area-inset-bottom)}
  .lp-bottom a{display:flex;flex-direction:column;align-items:center;gap:2px;padding:9px 0 8px;font-size:11px;color:#993556;cursor:pointer}
  .lp-bottom a .g{font-size:19px;line-height:1}
  .lp-bottom a.on{color:var(--lip);font-weight:700}
}
.lp-more{position:fixed;left:0;right:0;bottom:0;z-index:50;background:rgba(42,34,38,.35);display:none;top:0}
.lp-more.show{display:block}
.lp-more .sheet{position:absolute;left:0;right:0;bottom:0;background:#fff;border-radius:18px 18px 0 0;padding:18px 18px 34px}
.lp-more .sheet a{display:block;padding:14px 6px;font-size:16px;border-bottom:1px solid var(--line);color:#2a2226}
/* home */
.lp-mirror{max-width:440px;margin:4px auto 0}
.lp-mirror svg{width:100%;height:auto;display:block}
.lp-search{display:flex;align-items:center;gap:8px;border:1.5px solid var(--lip);border-radius:16px;background:#fff;padding:4px 6px 4px 16px;margin:18px auto 12px;max-width:640px}
.lp-search input{flex:1;border:0!important;outline:0;background:transparent!important;font:inherit;font-size:17px!important;padding:12px 0!important;min-width:0;color:#2a2226}
.lp-search button{border:0;background:var(--lip);color:#fff;width:44px;height:44px;border-radius:12px;font-size:20px;cursor:pointer}
.lp-chips{display:flex;flex-wrap:wrap;gap:8px;justify-content:center;max-width:720px;margin:0 auto 8px}
.lp-chip{font:inherit;font-size:13px;border:1px solid var(--line);background:var(--blush);color:#72243e;border-radius:999px;padding:7px 13px;font-size:13px;cursor:pointer}
.lp-chip:hover{border-color:var(--lip)}
.lp-h2{font-size:19px;font-weight:700;margin:30px 0 12px;color:#2a2226}
.lp-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(200px,1fr));gap:12px}
.lp-tile{display:block;background:#fff;border:1px solid var(--line);border-radius:16px;padding:16px;cursor:pointer;transition:transform .15s,border-color .15s}
.lp-tile:hover{transform:translateY(-2px);border-color:#e7b3c4}
.lp-tile .t{font-family:var(--script);font-weight:700;color:var(--lip);font-size:26px;line-height:1.1}
.lp-tile .d{font-size:13px;color:#7a5a63;margin-top:4px;line-height:1.45}
.lp-crown{display:flex;align-items:center;gap:12px;padding:10px 0;border-bottom:1px solid var(--line);cursor:pointer}
.lp-crown:last-child{border-bottom:0}
.lp-crown .av{width:42px;height:42px;border-radius:50%;background:var(--lip);color:#fff;display:flex;align-items:center;justify-content:center;font-weight:700;font-size:14px;flex:none}
.lp-crown .n{font-weight:700}.lp-crown .m{font-size:13px;color:#7a5a63}
.lp-soon{text-align:center;padding:50px 20px}
.lp-soon .big{font-family:var(--script);font-weight:700;color:var(--lip);font-size:clamp(36px,6vw,58px);line-height:1.1}
.lp-foot{font-size:12px;color:#7a5a63;text-align:center;margin:36px 0 0;line-height:1.6}
/* showpieces */
.sp-row{display:grid;grid-template-columns:minmax(120px,190px) 1fr 34px;align-items:center;gap:12px;margin:9px 0;font-size:14px;cursor:pointer}
.sp-track{height:16px;background:#f6d6e1;border-radius:99px;overflow:hidden}
.sp-fill{height:100%;width:0;background:#b3122e;border-radius:99px;transition:width 1.1s cubic-bezier(.2,.8,.2,1)}
.sp-n{font-weight:700;color:#8e0e24;text-align:right}
.sp-hearts{display:flex;flex-wrap:wrap;gap:3px}
.sp-hearts span{font-size:17px;line-height:1;color:#b3122e;transform:scale(0);transition:transform .35s cubic-bezier(.3,1.6,.5,1),color .12s;cursor:default}
.sp-hearts span.on{transform:scale(1)}
.sp-hearts span.hollow{color:transparent;-webkit-text-stroke:1.3px #b3122e}
.sp-cap{font-size:12px;color:#7a5a63;min-height:18px;margin-top:6px}
/* tribute */
.halo{display:inline-flex;flex-direction:column;align-items:center;line-height:1;color:#9c6b12;font-size:10px}
.halo svg{width:22px;height:12px}
.st-MISSC{background:#fff3d6;color:#6b4e12;border:1px solid #e0c27a}
@media (prefers-reduced-motion: reduce){.sp-fill,.sp-hearts span,.lp-tile{transition:none!important}.sp-hearts span{transform:none}}
"""
THEME += (ROOT / "scripts/lipstick_play.css").read_text(encoding="utf-8")
sub("</style>", THEME + "</style>", 1)

# ---------- 3. header, bottom tab bar, More sheet ----------
TABS = [("home", "Home", "&#9825;"), ("atlas", "Seasons", "&#9813;"), ("queens", "Queens", "&#9734;"),
        ("explore", "Explore", "&#10022;"), ("league", "League", "&#9878;"), ("shop", "Shop", "&#9830;"),
        ("about", "About", "&#8505;")]
top = ('<header class="lp-top"><div class="in"><a class="lp-brand" onclick="go(\'home\')">werkroom</a><nav class="lp-tabs">'
       + "".join(f'<a data-tab="{t}" onclick="go(\'{t}\')">{n}</a>' for t, n, g in TABS) + "</nav></div></header>")
bottom = ('<nav class="lp-bottom">' + "".join(f'<a data-tab="{t}" onclick="go(\'{t}\')"><span class="g">{g}</span>{n}</a>'
          for t, n, g in TABS[:4]) + '<a data-tab="more" onclick="lpMore(true)"><span class="g">&#8943;</span>More</a></nav>'
          '<div class="lp-more" onclick="lpMore(false)"><div class="sheet">'
          + "".join(f'<a data-tab="{t}" onclick="go(\'{t}\')">{n}</a>' for t, n, g in TABS[4:]) + "</div></div>")
sub('<div class="app">', top + '\n<div class="app">', 1)
sub('<div class="tooltip" id="tt"></div>', bottom + '\n<div class="tooltip" id="tt"></div>', 1)

# ---------- 4. hooks into existing views ----------
# Ask view: answer a question handed over from the Home question bar
sub("  card.append(log,chipbar,row);",
    "  card.append(log,chipbar,row);\n  if(window._ASK_PENDING){inp.value=_ASK_PENDING;window._ASK_PENDING='';setTimeout(fire,0);}", 1)
# Misua-style tribute cells in the two progression grids
sub("${st?`<span class=\"st st-${st}\" style=\"min-width:0;width:100%\" title=\"Ep ${e.episode_number}: ${STFULL[st]||st}\">${st}</span>`:''}",
    "${st?`<span class=\"st st-${st}\" style=\"min-width:0;width:100%\" title=\"Ep ${e.episode_number}: ${STFULL[st]||st}\">${st}</span>`:tributeCell(c,e,eps)}", 1)
sub("${st?`<span class=\"st st-${st}\" style=\"min-width:0;width:100%\">${st}</span>`:''}",
    "${st?`<span class=\"st st-${st}\" style=\"min-width:0;width:100%\">${st}</span>`:tributeCell(c,e,eps)}", 1)

# ---------- 5. new JS (before the initial buildNav/go) ----------
JS = ((ROOT / "scripts/lipstick.js").read_text(encoding="utf-8") + "\n" + (ROOT / "scripts/lipstick_play.js").read_text(encoding="utf-8")).replace("__MIRROR__", MIRROR.replace("`", "\\`"))
sub("buildNav();\ngo((location.hash||'#home').slice(1));", JS + "\nbuildNav();\ngo((location.hash||'#home').slice(1));", 1)

sub("<title>THE WERKROOM — A Drag Race Data Observatory</title>", "<title>The Werkroom — your #1 stop for everything Drag Race</title>", 1)
DEST.write_text(h, encoding="utf-8")
print(f"wrote {DEST} ({len(h):,} bytes)")
