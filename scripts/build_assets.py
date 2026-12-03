"""Gera os SVGs animados fixos do README.

Uso: python scripts/build_assets.py
"""
from svg import ACC, BG, FG, MUTED, OUT, P, PD, PL, panel, save, text


def banner():
    w, h = 900, 340
    particles = "".join(
        f'<circle class="dot" cx="{(i * 137) % w}" cy="{(i * 89) % h}" r="{1.5 + i % 3}" fill="{FG}" '
        f'style="animation-delay:-{i * 0.7:.1f}s;animation-duration:{6 + i % 5}s"/>'
        for i in range(34))
    body = (
        f'<defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop stop-color="{PL}"/>'
        f'<stop offset=".5" stop-color="{P}"/><stop offset="1" stop-color="{BG}"/></linearGradient>'
        f'<radialGradient id="r"><stop stop-color="{PL}" stop-opacity=".8"/><stop offset="1" stop-color="{PL}" stop-opacity="0"/></radialGradient></defs>'
        + panel(w, h, "url(#g)")
        + f'<g clip-path="url(#p)"><circle class="orb" cx="720" cy="60" r="240" fill="url(#r)"/>{particles}'
        + "".join(f'<circle class="ring" cx="740" cy="172" r="70" fill="none" stroke="{FG}" style="animation-delay:-{i * 1.3}s"/>' for i in range(3))
        + "</g>"
        + '<circle cx="740" cy="172" r="104" fill="none" stroke="#F2F5FA" stroke-opacity=".25" stroke-dasharray="4 9"/>'
        + "".join(f'<g class="orbit" style="animation-delay:-{i * 4}s"><circle cx="740" cy="68" r="{11 - i * 2}" fill="{FG}"/></g>' for i in range(3))
        + f'<g class="float">{text(740, 192, "</>", 58, font="T", weight=800, extra=chr(116) + "ext-anchor=" + chr(34) + "middle" + chr(34))}</g>'
        + f'<g class="in">{text(48, 70, "Olá, eu sou", 22, weight=600)}</g>'
        + f'<g class="in" style="animation-delay:.2s">{text(46, 145, "João Victor", 68, font="T", weight=800)}</g>'
        + f'<g class="in" style="animation-delay:.4s">{text(48, 185, "AI Engineer & Automation Specialist", 22, weight=600)}</g>'
        + f'<g class="in" style="animation-delay:.7s">{text(48, 252, "Eu transformo processos manuais", 25, font="T", weight=300)}'
        + f'{text(48, 287, "em sistemas inteligentes.", 31, font="T", weight=800)}'
        + f'<rect class="line" x="48" y="302" width="360" height="5" rx="2.5" fill="{ACC}"/></g>'
    )
    css = (".orbit{transform-origin:740px 172px;animation:orbit 12s linear infinite}@keyframes orbit{to{transform:rotate(360deg)}}"
           ".dot{opacity:.35;animation:drift 8s ease-in-out infinite}@keyframes drift{50%{transform:translate(14px,-22px);opacity:.9}}"
           ".orb{animation:orb 11s ease-in-out infinite}@keyframes orb{50%{transform:translate(-150px,110px)}}"
           ".ring{opacity:0;transform-origin:740px 172px;animation:ring 3.9s ease-out infinite}@keyframes ring{0%{transform:scale(.8);opacity:.6}100%{transform:scale(2.1);opacity:0}}"
           ".float{animation:float 5s ease-in-out infinite}@keyframes float{50%{transform:translateY(-12px)}}"
           ".in{animation:in .9s ease-out both}@keyframes in{from{opacity:0;transform:translateY(18px)}}"
           ".line{transform-origin:48px 0;animation:line 4s ease-in-out infinite}@keyframes line{0%{transform:scaleX(0)}30%,85%{transform:scaleX(1)}100%{transform:scaleX(0)}}")
    save("banner", w, h, "João Victor, AI Engineer e Automation Specialist. Eu transformo processos manuais em sistemas inteligentes.", body, css)


def terminal():
    w, h, cycle = 900, 422, 22
    lines = [
        ("$ quem-sou", PL), ("João Victor, desenvolvedor focado em IA e automação.", FG),
        ("$ o-que-sei-fazer", PL), ("Agentes de IA, automações, aplicações web, APIs e bancos de dados.", FG),
        ("$ como-trabalho", PL), ("Com IA no fluxo de desenvolvimento: Claude, Codex e Orca.", FG),
        ("$ o-que-me-move", PL), ("Pegar um problema real e entregar uma solução funcionando.", FG),
    ]
    body = panel(w, h) + f'<rect width="{w}" height="44" fill="#16213A" clip-path="url(#p)"/>'
    body += "".join(f'<circle cx="{28 + i * 22}" cy="22" r="6" fill="{c}"/>' for i, c in enumerate((PL, MUTED, FG)))
    body += text(450, 27, "joao@victor — terminal", 14, MUTED, extra='text-anchor="middle"')
    css = ""
    for i, (line, color) in enumerate(lines):
        y = 86 + i * 40 + (i // 2) * 6
        start, end = 3 + i * 9, 3 + i * 9 + 8
        body += text(34, y, line, 20, color, weight=700 if line.startswith("$") else 500)
        body += f'<rect class="c{i}" x="30" y="{y - 24}" width="846" height="34" fill="{BG}"/>'
        css += (f".c{i}{{opacity:0;animation:c{i} {cycle}s steps(48,end) infinite}}"
                f"@keyframes c{i}{{0%,{start}%{{opacity:1;transform:translateX(0)}}{end}%,96%{{opacity:1;transform:translateX(846px)}}"
                f"96.1%,100%{{opacity:1;transform:translateX(0)}}}}")
    body += f'<rect class="cur" x="34" y="398" width="12" height="4" fill="{ACC}"/>'
    css += ".cur{animation:blink 1s steps(1) infinite}@keyframes blink{50%{opacity:0}}"
    save("terminal", w, h, " ".join(line.lstrip("$ ") for line, _ in lines), body, css)


def solutions():
    w, h = 900, 240
    cards = [
        ("Agentes de IA", ["LLMs, RAG e fluxos", "multi-agente"], "M12 18h32v28H12z M28 18V8 M22 29h2 M34 29h2 M21 38h14"),
        ("Automação", ["Workflows com n8n,", "webhooks e APIs"], "M32 6L14 32h13l-3 20 20-28H31z"),
        ("Aplicações web", ["Interfaces em React,", "Next.js e TypeScript"], "M8 12h40v30H8z M8 21h40 M20 50h16"),
        ("Backend e dados", ["Python, Node.js,", "Supabase e Postgres"], "M12 28a8 8 0 1 0 .1 0 M44 8a8 8 0 1 0 .1 0 M44 36a8 8 0 1 0 .1 0 M19 32l18-14 M19 39l18 6"),
    ]
    body = ""
    for i, (title, desc, icon) in enumerate(cards):
        x = i * 228
        body += (f'<g class="card" style="animation-delay:{i * 0.15}s"><g transform="translate({x},12)">'
                 f'<rect x="1" y="1" width="214" height="214" rx="18" fill="{BG}" stroke="{PD}" stroke-width="2"/>'
                 f'<rect class="run" x="1" y="1" width="214" height="214" rx="18" fill="none" stroke="{PL}" stroke-width="3" pathLength="100" style="animation-delay:-{i * 1.2}s"/>'
                 f'<g transform="translate(24,26)"><path class="icon" style="animation-delay:-{i * 0.8}s" d="{icon}" fill="none" stroke="{PL}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></g>'
                 + text(20, 128, title, 17, font="T", weight=800)
                 + text(20, 164, desc[0], 15, MUTED) + text(20, 186, desc[1], 15, MUTED)
                 + "</g></g>")
    css = (".card{animation:up .8s ease-out both}@keyframes up{from{opacity:0;transform:translateY(24px)}}"
           ".run{stroke-dasharray:18 82;animation:run 4.8s linear infinite}@keyframes run{to{stroke-dashoffset:-100}}"
           ".icon{animation:bob 3.2s ease-in-out infinite}@keyframes bob{50%{transform:translateY(-6px)}}")
    save("solucoes", w, h, "O que eu sei fazer: agentes de IA, automação, aplicações web, backend e dados.", body, css)


def projects():
    items = [
        ("v1ctor-hub", "V1CTOR HUB", ["Hub de serviços e portfólio focado", "em automações de IA e web."], "Next.js · React · Framer Motion"),
        ("portfolio", "Vibe Portfolio", ["Experiência interativa com terminal,", "3D e contato direto."], "Next.js · TypeScript · Spline"),
        ("gu-cortes", "Gu Cortes", ["Agendamento para barbearia que", "bloqueia horário duplicado."], "Next.js · Supabase · Google Calendar"),
        ("dashboard", "Elite Terminal", ["Conversor cripto e fiat com", "dados em tempo real."], "JavaScript · Tailwind · Chart.js"),
        ("barbearia", "Barbearia do Léo", ["Agendamento pelo site e por bot", "no WhatsApp, com painel de gestão."], "React · Supabase · WhatsApp API · Groq"),
        ("crm-darvo", "CRM Darvô", ["CRM financeiro com portal do", "cliente, segurança e LGPD."], "React · TypeScript · Supabase"),
        ("florescer", "Espaço Florescer", ["Estudo de arquitetura: landing para", "psicóloga, com conteúdo fictício."], "Nuxt · GSAP · Lenis · Tailwind"),
    ]
    w, h = 440, 210
    for i, (slug, title, desc, stack) in enumerate(items):
        body = (panel(w, h)
                + f'<g clip-path="url(#p)"><rect class="shine" x="-160" y="-40" width="90" height="300" fill="{PL}" style="animation-delay:{i * 0.6}s"/></g>'
                + f'<rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="21" fill="none" stroke="{P}" stroke-width="2"/>'
                + f'<rect class="bar" x="28" y="28" width="56" height="5" rx="2.5" fill="{PL}"/>'
                + text(28, 78, title, 30, font="T", weight=800)
                + text(28, 114, desc[0], 17, MUTED) + text(28, 138, desc[1], 17, MUTED)
                + text(28, 178, stack, 15, PL, weight=700)
                + (f'<rect x="270" y="20" width="148" height="30" rx="15" fill="#16213A" stroke="{PL}"/>'
                   f'<circle class="live" cx="288" cy="35" r="5" fill="{ACC}"/>' + text(302, 40, "EM PRODUÇÃO", 13, weight=800)
                   if slug in ("barbearia", "crm-darvo") else
                   f'<g class="arrow"><path d="M386 56L406 36M390 36h16v16" fill="none" stroke="{FG}" stroke-width="3.5" stroke-linecap="round"/></g>'))
        css = (".shine{opacity:.14;transform:skewX(-18deg) translateX(-120px);animation:shine 5s ease-in-out infinite}"
               "@keyframes shine{0%{transform:skewX(-18deg) translateX(-120px)}55%,100%{transform:skewX(-18deg) translateX(760px)}}"
               ".bar{transform-origin:28px 0;animation:grow 3s ease-in-out infinite}@keyframes grow{50%{transform:scaleX(2.4)}}"
               ".live{animation:live 1.4s ease-in-out infinite}@keyframes live{50%{opacity:.25}}"
               ".arrow{animation:go 1.8s ease-in-out infinite}@keyframes go{50%{transform:translate(5px,-5px)}}")
        save(f"projeto-{slug}", w, h, f"{title}: {' '.join(desc)} {stack}", body, css)


def stack():
    w, h = 900, 150
    rows = [
        ["Claude", "Codex", "Orca", "OpenAI", "LangChain", "LangGraph", "Ollama", "pgvector", "n8n"],
        ["TypeScript", "React", "Next.js", "Python", "Node.js", "Supabase", "PostgreSQL", "Docker", "Cloudflare"],
    ]
    body = panel(w, h) + '<g clip-path="url(#p)">'
    css = "@keyframes slide{to{transform:translateX(var(--d))}}"
    for r, names in enumerate(rows):
        x, chips, widths = 0, [], []
        for name in names:
            widths.append((x, len(name) * 11 + 44, name))
            x += len(name) * 11 + 60
        total = x
        for copy in range(3):
            for cx, cw, name in widths:
                px, y = cx + copy * total, 24 + r * 58
                chips.append(f'<rect x="{px}" y="{y}" width="{cw}" height="44" rx="22" fill="{P if r == 0 else "#16213A"}" stroke="{PL}"/>'
                             + text(px + cw / 2, y + 28, name, 17, weight=700, extra='text-anchor="middle"'))
        shift = f"-{total}px"
        direction = "normal" if r == 0 else "reverse"
        body += f'<g class="r{r}">{"".join(chips)}</g>'
        css += f".r{r}{{--d:{shift};animation:slide {total / 45:.0f}s linear infinite {direction}}}"
    body += "</g>"
    save("stack", w, h, "Stack: " + ", ".join(rows[0] + rows[1]), body, css)


def cta():
    w, h = 900, 200
    body = (panel(w, h, P)
            + '<g clip-path="url(#p)">'
            + "".join(f'<circle class="wave" cx="450" cy="100" r="120" fill="none" stroke="{FG}" stroke-width="2" style="animation-delay:-{i}s"/>' for i in range(4))
            + "</g>"
            + text(450, 72, "Vamos construir algo juntos?", 34, font="T", weight=800, extra='text-anchor="middle"')
            + f'<g class="btn"><rect x="300" y="108" width="300" height="56" rx="28" fill="{ACC}"/>'
            + text(450, 143, "Fala comigo →", 21, BG, weight=800, extra='text-anchor="middle"') + "</g>")
    css = (".wave{opacity:0;transform-origin:450px 100px;animation:wave 4s linear infinite}@keyframes wave{0%{transform:scale(.4);opacity:.45}100%{transform:scale(4);opacity:0}}"
           ".btn{transform-origin:450px 136px;animation:beat 1.8s ease-in-out infinite}@keyframes beat{50%{transform:scale(1.07)}}")
    save("cta", w, h, "Vamos construir algo juntos? Fala comigo.", body, css)


OUT.mkdir(exist_ok=True)
for build in (banner, terminal, solutions, projects, stack, cta):
    build()
print(*(f"{p.name} {p.stat().st_size // 1024} KB" for p in sorted(OUT.glob("*.svg"))), sep="\n")
