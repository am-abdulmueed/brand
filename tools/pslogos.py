"""The BetaPix wordmarks (originals/*.svg) placed inside badges."""
import os, re, io
from PIL import Image
import resvg_py

HERE = os.path.dirname(os.path.abspath(__file__))
NAVY = "#0A1926"

def _load(name):
    s = open(os.path.join(HERE, "..", "originals", name + ".svg")).read()
    s = re.sub(r"<!--.*?-->", "", s, flags=re.S)
    w, h = map(int, re.search(r'viewBox="0 0 (\d+) (\d+)"', s).groups())
    png = resvg_py.svg_to_bytes(svg_string=s, width=w, height=h)
    box = Image.open(io.BytesIO(bytes(png))).getchannel("A").getbbox()
    inner = s[s.index(">", s.index("<svg")) + 1:s.rindex("</svg>")]
    return re.sub(r"\n\s*", "", inner), box

def logo(name, x, y, width, ink, boost, animated):
    """Markup, css and height of a wordmark `width` px wide with its top left at (x, y)."""
    inner, (x0, y0, x1, y1) = _load(name)
    k = width / (x1 - x0)
    defs, art = inner.split("</defs>")
    art = art.replace(NAVY, ink)
    art = re.sub(r'stroke-width="([\d.]+)"', lambda m: f'stroke-width="{float(m[1]) * boost:.1f}"', art)
    css = ""
    if animated:  # the outlines draw themselves, hold, then repeat
        art = re.sub(r"<(path|circle|rect) ", r'<\1 class="d" pathLength="1" ', art)
        css = (".d{stroke-dasharray:1 1.1;animation:draw 5s ease-in-out infinite}"
               "@keyframes draw{0%{stroke-dashoffset:1.05}40%,100%{stroke-dashoffset:0}}")
    body = f'{defs}</defs><g transform="translate({x - x0 * k:.2f} {y - y0 * k:.2f}) scale({k:.4f})">{art}</g>'
    return body, css, (y1 - y0) * k
