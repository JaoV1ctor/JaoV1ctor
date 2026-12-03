"""Funções comuns para gerar os SVGs. Requer fonttools e brotli."""
import base64
import io
import re
from html import escape, unescape
from pathlib import Path

from fontTools import subset
from fontTools.ttLib import TTFont

P, PL, PD = "#0038FF", "#4F7BFF", "#0028B8"
BG, FG, ACC, MUTED = "#0B1220", "#F2F5FA", "#FF6B3D", "#A9B8D6"

OUT = Path(__file__).resolve().parent.parent / "assets"
FONTS = Path(__file__).resolve().parent / "fonts"
FONT_FILES = {"T": FONTS / "titulo.woff2", "B": FONTS / "texto.woff2"}


def font_face(name, chars):
    font = TTFont(FONT_FILES[name])
    subsetter = subset.Subsetter()
    subsetter.populate(text=chars)
    subsetter.subset(font)
    font.flavor = "woff2"
    buf = io.BytesIO()
    font.save(buf)
    data = base64.b64encode(buf.getvalue()).decode()
    return f"@font-face{{font-family:{name};src:url(data:font/woff2;base64,{data}) format('woff2');font-weight:200 800}}"


def text(x, y, content, size, fill=FG, font="B", weight=500, extra=""):
    return (f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}" '
            f'font-family="{font},sans-serif" font-weight="{weight}" {extra}>{escape(content)}</text>')


def save(name, width, height, label, body, css="", out=OUT):
    chars = "".join(sorted(set(unescape(re.sub(r"<[^>]+>", "", body)) + " ")))
    style = font_face("T", chars) + font_face("B", chars) + css
    style += "@media (prefers-reduced-motion:reduce){*{animation:none!important}}"
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
           f'viewBox="0 0 {width} {height}" role="img" aria-label="{escape(label)}">'
           f"<title>{escape(label)}</title><style>{style}</style>{body}</svg>")
    (out / f"{name}.svg").write_text(svg, encoding="utf-8")


def panel(width, height, fill=BG, uid="p"):
    return (f'<defs><clipPath id="{uid}"><rect width="{width}" height="{height}" rx="22"/></clipPath></defs>'
            f'<rect width="{width}" height="{height}" rx="22" fill="{fill}"/>')
