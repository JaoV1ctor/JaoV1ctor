"""Gera o painel "No meu radar" a partir de radar.json e dos repositórios públicos.

Uso: python scripts/build_radar.py [pasta de saída]
"""
import json
import os
import sys
import urllib.request
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

from svg import ACC, BG, FG, MUTED, OUT, P, PD, PL, panel, save, text

ROOT = Path(__file__).resolve().parent.parent
USER = "JaoV1ctor"
STEP = 4  # segundos de cada item na tela


def recent_repos(config, now, limit=2):
    """Repositórios públicos próprios com push nos últimos 90 dias."""
    headers = {"User-Agent": "readme-radar", "Accept": "application/vnd.github+json"}
    if os.environ.get("GITHUB_TOKEN"):
        headers["Authorization"] = f"Bearer {os.environ['GITHUB_TOKEN']}"
    url = f"https://api.github.com/users/{USER}/repos?sort=pushed&per_page=30"
    try:
        with urllib.request.urlopen(urllib.request.Request(url, headers=headers), timeout=30) as response:
            repos = json.load(response)
    except OSError as error:
        print(f"Aviso: repositórios não consultados ({error})")
        return []
    items = []
    for repo in repos:
        pushed = datetime.fromisoformat(repo["pushed_at"].replace("Z", "+00:00"))
        if repo["fork"] or repo["name"] == USER or repo["name"] in config["ignorar_repos"]:
            continue
        if now - pushed > timedelta(days=90):
            continue
        title = config["nomes_repos"].get(repo["name"], repo["name"].replace("-", " ").replace("_", " "))
        detail = f"{repo['language'] or 'Código'} · último push em {pushed:%d/%m/%Y}"
        items.append({"titulo": title[:32], "detalhe": detail})
    return items[:limit]


def window(items, turn, size=2):
    """Itens da vez: a janela avança uma posição a cada turno e volta ao início no fim."""
    return [items[(turn + i) % len(items)] for i in range(min(size, len(items)))]


def main():
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else OUT
    out.mkdir(parents=True, exist_ok=True)
    config = json.loads((ROOT / "radar.json").read_text(encoding="utf-8"))
    now = datetime.now(timezone(timedelta(hours=-3)))
    monday = now.date() - timedelta(days=now.weekday())
    week = (monday - date.fromisoformat(config["inicio"])).days // 7
    rows = [
        ("CONSTRUINDO", PL, window(config["construindo"], week // 2) + recent_repos(config, now, limit=1)),
        ("ESTUDANDO", "#7FE0FF", window(config["estudando"], week)),
        ("PRÓXIMO PASSO", ACC, window(config["proximo"], week // 3)),
    ]
    w, h = 900, 440
    cx, cy = 752, 250
    body = (panel(w, h)
            + f'<defs><linearGradient id="s" x1="0" y1="0" x2="1" y2="1"><stop stop-color="{PL}" stop-opacity="0"/><stop offset="1" stop-color="{PL}" stop-opacity=".65"/></linearGradient></defs>'
            + f'<rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="21" fill="none" stroke="{PD}" stroke-width="2"/>'
            + text(34, 54, "No meu radar", 30, font="T", weight=800)
            + f'<circle class="live" cx="640" cy="45" r="6" fill="{PL}"/>'
            + text(866, 51, f"semana de {monday:%d/%m/%Y}", 15, MUTED, extra='text-anchor="end"'))
    css = (".live{animation:live 1.6s ease-in-out infinite}@keyframes live{50%{opacity:.2}}")

    # radar à direita
    body += "".join(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{P}" stroke-opacity=".55"/>' for r in (36, 74, 112))
    body += f'<path d="M{cx - 112} {cy}h224M{cx} {cy - 112}v224" stroke="{P}" stroke-opacity=".35"/>'
    body += f'<g class="sweep"><path d="M{cx} {cy}L{cx + 112} {cy}A112 112 0 0 0 {cx + 79} {cy - 79}Z" fill="url(#s)" transform="rotate(45 {cx} {cy})"/></g>'
    for i, (dx, dy, color) in enumerate(((48, -52, PL), (-66, 18, "#7FE0FF"), (22, 70, ACC))):
        body += (f'<circle class="ping" cx="{cx + dx}" cy="{cy + dy}" r="6" fill="{color}" style="animation-delay:-{i * 1.7}s;transform-origin:{cx + dx}px {cy + dy}px"/>'
                 f'<circle cx="{cx + dx}" cy="{cy + dy}" r="4" fill="{color}"/>')
    css += (f".sweep{{transform-origin:{cx}px {cy}px;animation:sweep 5s linear infinite}}@keyframes sweep{{to{{transform:rotate(360deg)}}}}"
            ".ping{opacity:0;animation:ping 2.6s ease-out infinite}@keyframes ping{0%{opacity:.8}100%{opacity:0;transform:scale(3.6)}}")

    for r, (label, color, items) in enumerate(rows):
        y, count = 84 + r * 114, len(items)
        total = count * STEP
        body += (f'<rect x="28" y="{y}" width="570" height="100" rx="16" fill="#121C34"/>'
                 f'<rect x="28" y="{y + 18}" width="5" height="64" rx="2.5" fill="{color}"/>'
                 + text(54, y + 28, label, 13, color, weight=800, extra='letter-spacing="2.5"'))
        for i, item in enumerate(items):
            hidden = "" if i == 0 else 'opacity="0"'
            body += (f'<g class="n{count}" {hidden} style="animation-delay:{i * STEP + r * 0.4:.1f}s">'
                     + text(54, y + 58, item["titulo"], 23, font="T", weight=800)
                     + text(54, y + 82, item["detalhe"], 14, MUTED) + "</g>")
            dot = 574 - (count - 1 - i) * 16
            body += (f'<circle cx="{dot}" cy="{y + 23}" r="3.5" fill="#2A3759"/>'
                     f'<circle class="n{count}" {hidden} cx="{dot}" cy="{y + 23}" r="4" fill="{color}" style="animation-delay:{i * STEP + r * 0.4:.1f}s"/>')
        body += (f'<clipPath id="b{r}"><rect x="54" y="{y + 91}" width="520" height="3" rx="1.5"/></clipPath>'
                 f'<rect x="54" y="{y + 91}" width="520" height="3" rx="1.5" fill="#2A3759"/>'
                 f'<g clip-path="url(#b{r})"><rect class="beam" x="-100" y="{y + 91}" width="150" height="3" fill="{color}" style="animation-delay:-{r * 0.9}s"/></g>')
        if f".n{count}{{" not in css:
            slot = 100 / count
            css += (f".n{count}{{animation:n{count} {total}s ease-in-out infinite backwards}}"
                    f"@keyframes n{count}{{0%{{opacity:0;transform:translateY(10px)}}{slot * .12:.2f}%,{slot * .9:.2f}%{{opacity:1;transform:translateY(0)}}"
                    f"{slot:.2f}%{{opacity:0;transform:translateY(-10px)}}100%{{opacity:0}}}}")
    css += ".beam{animation:beam 2.8s linear infinite}@keyframes beam{to{transform:translateX(780px)}}"
    label = " ".join(f"{name}: " + ", ".join(i["titulo"] for i in items) + "." for name, _, items in rows)
    save("radar", w, h, label, body, css, out=out)
    print(label)


if __name__ == "__main__":
    main()
