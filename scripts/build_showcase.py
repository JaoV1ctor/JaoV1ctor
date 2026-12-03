"""Gera o estudo de caso da barbearia e a vitrine de projetos.

Uso: python scripts/build_showcase.py
Os prints em assets/prints são capturas das páginas públicas.
"""
import base64

from svg import ACC, BG, FG, MUTED, OUT, P, PD, PL, panel, save, text

CARD = "#121C34"
CYAN = "#7FE0FF"


def case_study():
    w, h = 900, 500
    body = (panel(w, h)
            + f'<rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="21" fill="none" stroke="{PD}" stroke-width="2"/>'
            + text(34, 54, "Caso: Barbearia do Léo", 30, font="T", weight=800)
            + f'<rect x="718" y="28" width="148" height="32" rx="16" fill="{CARD}" stroke="{PL}"/>'
            + f'<circle class="live" cx="737" cy="44" r="5" fill="{ACC}"/>' + text(751, 49, "EM PRODUÇÃO", 13, weight=800)
            + text(34, 96, "PROBLEMA", 13, PL, weight=800, extra='letter-spacing="2.5"')
            + text(34, 122, "Marcar horário sem o Léo precisar parar o corte para responder no celular.", 17))
    links = ["M154 246C195 246 195 196 236 196", "M154 246C195 246 195 296 236 296",
             "M406 196C447 196 447 246 488 246", "M406 296C447 296 447 246 488 246",
             "M648 246C689 246 689 196 730 196", "M648 246C689 246 689 296 730 296"]
    for i, d in enumerate(links):
        body += (f'<path d="{d}" fill="none" stroke="{P}" stroke-opacity=".5" stroke-width="2"/>'
                 f'<path class="flow" d="{d}" fill="none" stroke="{CYAN}" stroke-width="5" stroke-linecap="round" pathLength="100" style="animation-delay:{(i // 2) * 0.8}s"/>')
    nodes = [(34, 216, 120, "Cliente", "manda um oi", 0), (236, 166, 170, "WhatsApp", "bot com IA", 1),
             (236, 266, 170, "Site", "agenda online", 1), (488, 216, 160, "Supabase", "banco e regras", 2),
             (730, 166, 136, "Painel", "visão do Léo", 3), (730, 266, 136, "Lembretes", "por e-mail", 3)]
    for x, y, width, title, detail, order in nodes:
        body += (f'<rect x="{x}" y="{y}" width="{width}" height="60" rx="14" fill="{CARD}" stroke="{PD}"/>'
                 f'<rect class="glow" x="{x}" y="{y}" width="{width}" height="60" rx="14" fill="none" stroke="{CYAN}" stroke-width="2.5" style="animation-delay:{order * 0.8}s"/>'
                 + text(x + width / 2, y + 27, title, 17, font="T", weight=800, extra='text-anchor="middle"')
                 + text(x + width / 2, y + 46, detail, 12, MUTED, extra='text-anchor="middle"'))
    body += text(34, 362, "DECISÕES TÉCNICAS", 13, PL, weight=800, extra='letter-spacing="2.5"')
    decisions = [("IA com limite", ["A IA só entende a intenção.", "A resposta vem de texto fixo."], PL),
                 ("Sem horário duplicado", ["Trava no banco impede dois", "clientes no mesmo horário."], CYAN),
                 ("Dados protegidos", ["Regras no banco barram a leitura", "de dados por visitantes."], ACC)]
    for i, (title, lines, color) in enumerate(decisions):
        x = 34 + i * 280
        body += (f'<g class="up" style="animation-delay:{0.2 + i * 0.25}s"><rect x="{x}" y="378" width="266" height="94" rx="14" fill="{CARD}"/>'
                 f'<rect x="{x + 16}" y="378" width="44" height="4" rx="2" fill="{color}"/>'
                 + text(x + 16, 411, title, 17, font="T", weight=800)
                 + text(x + 16, 436, lines[0], 13, MUTED) + text(x + 16, 456, lines[1], 13, MUTED) + "</g>")
    css = (".live{animation:live 1.4s ease-in-out infinite}@keyframes live{50%{opacity:.25}}"
           ".flow{stroke-dasharray:7 200;stroke-dashoffset:7;animation:flow 3.2s linear infinite backwards}@keyframes flow{0%{stroke-dashoffset:7}35%,100%{stroke-dashoffset:-100}}"
           ".glow{opacity:0;animation:glow 3.2s ease-in-out infinite}@keyframes glow{12%{opacity:1}40%,100%{opacity:0}}"
           ".up{animation:up .8s ease-out both}@keyframes up{from{opacity:0;transform:translateY(18px)}}")
    save("caso-barbearia", w, h, "Caso Barbearia do Léo, em produção. Cliente agenda pelo WhatsApp ou pelo site, o Supabase aplica as regras, o painel mostra a agenda e lembretes saem por e-mail.", body, css)


def photo(name):
    return "data:image/jpeg;base64," + base64.b64encode((OUT / "prints" / f"{name}.jpg").read_bytes()).decode()


def showcase():
    w, h, step = 900, 560, 5
    # (print, título, descrição, endereço mostrado na barra, altura da imagem)
    pages = [
        ("barbearia", "Barbearia do Léo", "Sistema de agendamento em produção", None, 923),
        ("crm", "CRM Darvô", "CRM financeiro em produção · tela de acesso", "acesso restrito", 475),
        ("florescer", "Espaço Florescer", "Site institucional para psicóloga", "Nuxt · GSAP · Lenis", 475),
    ]
    count = len(pages)
    total, show = step * count, 100 / count
    body = (panel(w, h)
            + f'<rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="21" fill="none" stroke="{PD}" stroke-width="2"/>')

    def phone(name, delay, image_height):
        return (f'<rect x="318" y="96" width="264" height="446" rx="34" fill="#05080F" stroke="{PL}" stroke-width="2"/>'
                f'<clipPath id="phone"><rect x="330" y="108" width="240" height="422" rx="24"/></clipPath>'
                f'<g clip-path="url(#phone)"><image class="phone" style="animation-delay:{delay}s" x="330" y="108" width="240" height="{image_height}" href="{photo(name)}"/></g>'
                + text(150, 300, "Agendamento", 22, font="T", weight=800, extra='text-anchor="middle"')
                + text(150, 328, "online, no celular", 15, MUTED, extra='text-anchor="middle"')
                + text(750, 300, "No ar", 22, font="T", weight=800, extra='text-anchor="middle"')
                + text(750, 328, "para clientes reais", 15, MUTED, extra='text-anchor="middle"'))

    def browser(i, name, address, image_height):
        move = "scroll" if image_height > 480 else "zoom"
        return (f'<rect x="70" y="96" width="760" height="446" rx="14" fill="#05080F" stroke="{PL}" stroke-width="2"/>'
                + "".join(f'<circle cx="{94 + j * 18}" cy="116" r="5" fill="{c}"/>' for j, c in enumerate((PL, CYAN, MUTED)))
                + f'<rect x="270" y="105" width="360" height="22" rx="11" fill="{CARD}"/>'
                + text(450, 121, address, 12, MUTED, extra='text-anchor="middle"')
                + f'<clipPath id="w{i}"><rect x="72" y="136" width="756" height="404"/></clipPath>'
                + f'<g clip-path="url(#w{i})"><image class="{move}" style="animation-delay:{i * step}s" x="70" y="136" width="760" height="{image_height}" href="{photo(name)}"/></g>')

    for i, (name, title, detail, address, image_height) in enumerate(pages):
        hidden = "" if i == 0 else 'opacity="0"'
        dots = "".join(f'<circle cx="{866 - (count - 1 - j) * 20}" cy="44" r="5" fill="{CYAN if j == i else "#2A3759"}"/>' for j in range(count))
        content = phone(name, i * step, image_height) if address is None else browser(i, name, address, image_height)
        body += (f'<g class="slide" {hidden} style="animation-delay:{i * step}s">'
                 + text(34, 48, title, 28, font="T", weight=800) + text(34, 76, detail, 15, MUTED) + dots + content + "</g>")

    def move(cls, end):
        return (f".{cls}{{animation:{cls} {total}s ease-in-out infinite backwards}}"
                f"@keyframes {cls}{{0%,{show * .15:.2f}%{{transform:translateY(0)}}{show * .9:.2f}%,99%{{transform:translateY({end}px)}}100%{{transform:translateY(0)}}}}")

    css = (f".slide{{animation:slide {total}s ease-in-out infinite backwards}}"
           f"@keyframes slide{{0%{{opacity:0}}{show * .1:.2f}%,{show * .92:.2f}%{{opacity:1}}{show * 1.04:.2f}%,100%{{opacity:0}}}}"
           + move("phone", -501) + move("scroll", -225)
           + f".zoom{{transform-origin:450px 338px;animation:zoom {total}s ease-in-out infinite backwards}}"
           + f"@keyframes zoom{{0%{{transform:scale(1)}}{show:.2f}%,99%{{transform:scale(1.08)}}100%{{transform:scale(1)}}}}")
    names = ", ".join(page[1] for page in pages)
    save("vitrine", w, h, f"Vitrine animada com telas dos projetos: {names}.", body, css)


if __name__ == "__main__":
    case_study()
    showcase()
    for name in ("caso-barbearia", "vitrine"):
        print(name, (OUT / f"{name}.svg").stat().st_size // 1024, "KB")
