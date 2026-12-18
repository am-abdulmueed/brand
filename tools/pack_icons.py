#!/usr/bin/env python3
"""Icon pack -> v1/icons, so the gallery and manifest cover the whole set.

For every entry in metadata.json this writes, next to the Brand launcher icons:
  <id>.svg           static icon (copy of svg/<Source>)
  <id>-animated.svg  same drawing, foreground beats like the Brand icons
  <id>-512.png       512px PNG (copy of previews/<Id>.png)

  python3 pack_icons.py
"""
import json, os, re, shutil

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, ".."))
OUT = os.path.join(ROOT, "v1", "icons")
BG = '<path d="M0 0L512 0L512 512L0 512Z"'
CSS = ('<style>.a{transform-origin:256px 256px;animation:beat 2.4s ease-in-out infinite}'
       '@keyframes beat{0%,100%{transform:scale(1)}12%{transform:scale(1.06)}24%{transform:scale(1)}}'
       '@media (prefers-reduced-motion: reduce){*{animation:none!important}}</style>')

def meta():
    return json.load(open(os.path.join(ROOT, "metadata.json"), encoding="utf-8-sig"))

def icon_id(m):
    return re.sub(r"_am_abdulmueed_\d+$|_\d+$", "", os.path.splitext(m["Source"])[0])

def ids():
    return {icon_id(m) for m in meta()}

def animate(svg, alt):
    body = re.sub(r"^<\?xml[^>]*\?>\s*", "", svg).strip()
    head, inner = re.match(r"(<svg[^>]*>)(.*)</svg>", body, re.S).groups()
    head = head.replace("<svg ", f'<svg role="img" aria-label="{alt}" ', 1)
    title = re.search(r"<title>.*?</title>", inner, re.S)
    title = title.group(0) if title else ""
    inner = inner.replace(title, "", 1)
    defs = re.search(r"<defs>.*?</defs>", inner, re.S)
    defs = defs.group(0) if defs else ""
    inner = inner.replace(defs, "", 1)
    bg = ""
    if inner.lstrip().startswith(BG):
        end = inner.index("/>") + 2
        bg, inner = inner[:end], inner[end:]
    return f'{head}{title}{CSS}{defs}{bg}<g class="a">{inner}</g></svg>'

def build():
    os.makedirs(OUT, exist_ok=True)
    for m in meta():
        i, alt = icon_id(m), f"PluginStream icon: {m['Name']}"
        src = open(os.path.join(ROOT, "svg", m["Source"]), encoding="utf-8").read()
        svg = re.sub(r"<title>.*?</title>", f"<title>{alt}</title>", src, 1)
        static = svg.replace("<svg ", f'<svg role="img" aria-label="{alt}" ', 1)
        open(os.path.join(OUT, f"{i}.svg"), "w", encoding="utf-8", newline="\n").write(static)
        open(os.path.join(OUT, f"{i}-animated.svg"), "w", encoding="utf-8", newline="\n").write(animate(svg, alt))
        shutil.copyfile(os.path.join(ROOT, "previews", f"{m['Id']}.png"), os.path.join(OUT, f"{i}-512.png"))
    print(len(meta()), "icon pack icons ->", OUT)

if __name__ == "__main__":
    build()
