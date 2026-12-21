# -*- coding: utf-8 -*-
"""The look of the site, for pages made by a script (ops/make_radiniai.py).

Copied from the hand-written pages docs/index.html and docs/metodika.html (2026-12-18): fonts,
colours, the sticky top bar with the ltlaw wordmark, the black pill buttons and the footer.
Those two pages keep their own copy; when their top bar or footer changes, change it here too.

The top bar is <header class="site-nav">, not class="nav" as on the hand-written pages:
docs/radiniai.html already uses .nav for its four impact cards, and its script looks them up.
"""

FONTS = """<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=Source+Serif+4:opsz,wght@8..60,400;8..60,500&display=swap" rel="stylesheet">"""

CSS = r"""
:root {
  --white: #ffffff;
  --grey: #f3f4f6;
  --dark: #222425;
  --ink: #000000;
  --text: #222425;
  --soft: #5f6368;
  --fade: #84888d;
  --line: #e2e4e8;
  --line-strong: #cfd3d8;
  --pen: #d4302a;
  --ok: #1f7a3a;
  --wait: #b5600b;
  --orange: #d9822b;
  --serif: "Source Serif 4", Georgia, "Times New Roman", serif;
  --sans: "Inter", system-ui, -apple-system, "Segoe UI", Roboto, Arial, sans-serif;
  --wrap: min(100% - 7.5rem, 76rem);
}
* { box-sizing: border-box; }
em, i { font-style: normal; }
html { -webkit-text-size-adjust: 100%; scroll-padding-top: 5rem; }
body { margin: 0; background: var(--white); color: var(--text); font-family: var(--sans); font-size: 1rem; line-height: 1.5; -webkit-font-smoothing: antialiased; }
a { color: inherit; }
.skip { position: absolute; left: 1rem; top: -5rem; z-index: 20; padding: .6rem 1rem; border-radius: 0 0 8px 8px; background: var(--ink); color: #fff; font-size: .95rem; font-weight: 500; text-decoration: none; }
.skip:focus { top: 0; }
p, h1, h2, h3, h4, h5 { margin: 0; }
.wrap { width: var(--wrap); margin: 0 auto; }
.fade { color: var(--fade); }

.pill { display: inline-flex; align-items: center; gap: .4rem; padding: .55rem 1.05rem .6rem; border: 1px solid var(--ink); border-radius: 999px; background: var(--ink); color: #fff; font-family: var(--sans); font-size: 1rem; font-weight: 500; letter-spacing: .01em; line-height: 1.3; text-decoration: none; white-space: nowrap; transition: background .2s, color .2s; }
.pill:hover { background: #333; border-color: #333; }
.pill.ghost { background: transparent; color: var(--ink); }
.pill.ghost:hover { background: var(--ink); color: #fff; }

.site-nav { position: sticky; top: 0; z-index: 10; background: rgba(255, 255, 255, .96); border-bottom: 1px solid var(--line); backdrop-filter: saturate(1.4) blur(8px); }
.site-nav .wrap { height: 4rem; display: flex; align-items: center; gap: 2.25rem; }
.logo { position: relative; display: inline-block; text-decoration: none; color: var(--ink); font-family: var(--serif); font-variation-settings: "opsz" 22; font-weight: 500; font-size: 1.55rem; line-height: 1; letter-spacing: -.035em; white-space: nowrap; }
.logo svg { position: absolute; left: -3px; bottom: -7px; width: calc(100% + 6px); height: 8px; overflow: visible; filter: url(#pen-tex); }
.logo path { fill: none; stroke: var(--pen); stroke-width: 2.6; stroke-linecap: round; }
.links { display: flex; gap: 1.75rem; font-size: .92rem; }
.links a { text-decoration: none; color: #222; white-space: nowrap; }
.links a:hover { text-decoration: underline; text-underline-offset: 3px; }
.links a[aria-current="page"] { text-decoration: underline; text-decoration-color: var(--pen); text-decoration-thickness: 2px; text-underline-offset: 6px; }
.site-nav .right { margin-left: auto; display: flex; gap: .5rem; }

footer { border-top: 1px solid var(--line); }
footer .wrap { display: flex; justify-content: space-between; gap: 2rem; padding: 2.25rem 0 3rem; font-size: .85rem; line-height: 1.55; color: #666; }
footer p { max-width: 40rem; }
footer nav { display: flex; flex-wrap: wrap; gap: .4rem 1.5rem; white-space: nowrap; }
footer a { color: #444; }

@media (max-width: 1150px) {
  .site-nav .wrap { gap: 1.6rem; }
  .links { gap: 1.15rem; }
}
@media (max-width: 1000px) {
  :root { --wrap: min(100% - 3rem, 76rem); }
}
@media (max-width: 700px) {
  :root { --wrap: min(100% - 2.5rem, 76rem); }
  .site-nav .wrap { gap: 1rem; }
  .site-nav .right { display: none; }
  .links { margin-left: auto; gap: 1.1rem; }
  .logo { font-size: 1.4rem; }
  footer .wrap { flex-direction: column; }
}
@media (prefers-reduced-motion: reduce) {
  .pill { transition: none; }
}
"""

# the rough red line under the wordmark
PEN = """<svg width="0" height="0" style="position:absolute" aria-hidden="true" focusable="false">
  <filter id="pen-tex" x="-10%" y="-30%" width="120%" height="160%">
    <feTurbulence type="fractalNoise" baseFrequency=".75" numOctaves="2" seed="2" result="wob"/>
    <feDisplacementMap in="SourceGraphic" in2="wob" scale="2.6" xChannelSelector="R" yChannelSelector="G" result="rough"/>
    <feTurbulence type="fractalNoise" baseFrequency="1.3" numOctaves="1" seed="9" result="grain"/>
    <feColorMatrix in="grain" type="matrix" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 -1.5 1.55" result="mask"/>
    <feComposite in="rough" in2="mask" operator="in"/>
  </filter>
</svg>"""

# the top bar of docs/metodika.html, with no link marked as the current page
TOPNAV = """<header class="site-nav">
  <div class="wrap">
    <a class="logo" href="./" aria-label="ltlaw, į pradžią">ltlaw<svg viewBox="0 0 100 8" preserveAspectRatio="none" aria-hidden="true"><path d="M2 5 C 22 2, 48 7, 70 4 S 92 3, 98 5"/></svg></a>
    <nav class="links" aria-label="Puslapiai">
      <a href="./">Pradžia</a>
      <a href="radiniai.html" aria-current="page">Radiniai</a>
      <a href="metodika.html">Metodika</a>
    </nav>
    <div class="right">
      <a class="pill ghost" href="https://github.com/MykolasMi/ltlaw">GitHub</a>
      <a class="pill" href="radiniai.html">Visos klaidos</a>
    </div>
  </div>
</header>"""

FOOTER = """<footer>
  <div class="wrap">
    <p>Nepriklausomas studentų projektas. Įstatymų tekstai paimti iš Teisės aktų registro (e-tar.lt).</p>
    <nav aria-label="Apačia">
      <a href="./">Pradžia</a>
      <a href="radiniai.html">Visos klaidos</a>
      <a href="metodika.html">Metodika</a>
      <a href="https://github.com/MykolasMi/ltlaw">GitHub</a>
    </nav>
  </div>
</footer>"""
