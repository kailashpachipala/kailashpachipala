#!/usr/bin/env python3
"""Generate Kailash Pachipala's GitHub profile cards (dark + light SVG).

Design language inspired by ilramdhan's profile: near-black cards, warm
off-white text, lime accent, mono uppercase labels, rounded corners.
All content is Kailash's own, checked Dec 2026. Edit this file, re-run it,
and commit the regenerated SVGs under profile/cards/.
"""
import html
import os

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "cards")
os.makedirs(OUT, exist_ok=True)

SANS = "'Segoe UI', Inter, Helvetica, Arial, sans-serif"
MONO = "ui-monospace, 'SF Mono', Consolas, 'Liberation Mono', monospace"

THEMES = {
    "dark": dict(bg="#161616", border="#2A2A2A", text="#F4F1EA",
                 muted="#A8A59E", faint="#77746E", accent="#CDF564",
                 accent_text="#161616", chip="#1F1F1F", bar_track="#2A2A2A"),
    "light": dict(bg="#FBFAF6", border="#DDD8CC", text="#161616",
                  muted="#5C594F", faint="#8A867B", accent="#CDF564",
                  accent_text="#161616", chip="#F0EDE3", bar_track="#E4E0D2"),
}
DARK = dict(THEMES["dark"], bg="#121212")


def esc(s):
    return html.escape(str(s), quote=True)


def svg(w, h, body, label, theme):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" '
        f'viewBox="0 0 {w} {h}" role="img" aria-label="{esc(label)}">\n'
        f"<title>{esc(label)}</title>\n"
        f'<rect x="0.5" y="0.5" width="{w-1}" height="{h-1}" rx="18" '
        f'fill="{theme["bg"]}" stroke="{theme["border"]}"/>\n{body}\n</svg>\n'
    )


def text(x, y, s, size, fill, weight=400, family=SANS, anchor="start",
         spacing=None, style=""):
    ls = f' letter-spacing="{spacing}"' if spacing else ""
    st = f' style="{style}"' if style else ""
    return (f'<text x="{x}" y="{y}" font-family="{family}" font-size="{size}" '
            f'font-weight="{weight}" fill="{fill}" text-anchor="{anchor}"{ls}{st}>'
            f"{esc(s)}</text>")


def label(x, y, s, t):
    return text(x, y, s.upper(), 10.5, t["faint"], 600, MONO, spacing="1.6")


def accent_bar(x, y, h, t):
    return f'<rect x="{x}" y="{y}" width="5" height="{h}" rx="2.5" fill="{t["accent"]}"/>'

def chip(x, y, s, t, mono=False):
    w = 18 + len(s) * (7.2 if mono else 7.6)
    return (
        f'<rect x="{x}" y="{y}" width="{w:.0f}" height="26" rx="13" '
        f'fill="{t["chip"]}" stroke="{t["border"]}"/>'
        + text(x + w / 2, y + 17.5, s, 12, t["text"], 600,
               MONO if mono else SANS, anchor="middle")
    ), w


def save(name, content):
    with open(os.path.join(OUT, name), "w", encoding="utf-8") as f:
        f.write(content)
    print("wrote", name)


# ---------------------------------------------------------------- hero
def hero():
    t = DARK
    b = []
    # decorative dot grid, top right
    for r in range(5):
        for c in range(9):
            b.append(f'<circle cx="{640 + c * 26}" cy="{52 + r * 26}" r="2.2" '
                     f'fill="#2E2E2E"/>')
    b.append(f'<circle cx="792" cy="300" r="120" fill="none" stroke="#232323" stroke-width="1.5"/>')
    b.append(f'<circle cx="792" cy="300" r="82" fill="none" stroke="#2A2A2A" stroke-width="1.5"/>')
    b.append(text(792, 322, "KP", 64, "#242424", 800, SANS, anchor="middle"))
    b.append(accent_bar(44, 44, 348, t))
    b.append(text(72, 66, "GITHUB.COM/KAILASHPACHIPALA", 12, t["muted"], 600, MONO, spacing="2"))
    # open-to pill
    pill = "● OPEN TO REMOTE INTERNSHIPS"
    w = 24 + len(pill) * 7.4
    b.append(f'<rect x="{900 - 44 - w:.0f}" y="42" width="{w:.0f}" height="30" rx="15" fill="none" stroke="{t["accent"]}"/>')
    b.append(text(900 - 44 - w / 2, 62, pill, 11.5, t["accent"], 700, MONO, anchor="middle", spacing="0.6"))
    b.append(text(70, 158, "Kailash", 84, t["text"], 800, spacing="-2"))
    b.append(text(70, 240, "Pachipala", 84, t["text"], 800, spacing="-2"))
    b.append(text(72, 288, "BTech AI & ML Student  ·  Cloud & AI Builder", 25, t["accent"], 700))
    b.append(text(72, 322, "Focused on machine learning, generative AI, and cloud", 17, t["muted"]))
    b.append(text(72, 346, "technologies — building practical, deployable solutions.", 17, t["muted"]))
    b.append(f'<line x1="72" y1="368" x2="856" y2="368" stroke="{t["border"]}"/>')
    cols = [("STUDYING", "BTech AI & ML · Aditya University '29"),
            ("BASED IN", "Kakinada, Andhra Pradesh"),
            ("PORTFOLIO", "kailash-pachipala-portfolio.vercel.app")]
    xs = [72, 392, 612]
    for (k, v), x in zip(cols, xs):
        b.append(label(x, 392, k, t))
        b.append(text(x, 414, v, 13.5, t["text"], 600))
    save("hero.svg", svg(900, 436, "\n".join(b),
                         "Kailash Pachipala, AI/ML and Cloud Builder", t))


# ---------------------------------------------------------------- cards
def stats(t):
    b = [accent_bar(28, 30, 150, t), label(52, 48, "At a glance", t)]
    cells = [("27", "public repositories"), ("8", "certifications"),
             ("9.78", "CGPA so far"), ("2029", "BTech graduation")]
    for i, (num, cap) in enumerate(cells):
        x = 52 + (i % 2) * 196
        y = 96 + (i // 2) * 62
        b.append(text(x, y, num, 34, t["text"], 800))
        b.append(text(x, y + 22, cap, 12.5, t["muted"]))
    return svg(450, 210, "\n".join(b),
               "At a glance: 27 public repositories, 8 certifications, 9.78 CGPA, class of 2029", t)


def certs(t):
    rows = [("AZ-900", "Microsoft Azure Fundamentals", "Apr 2026"),
            ("AI-900", "Microsoft Azure AI Fundamentals", "Jun 2026"),
            ("OCI", "Oracle GenAI Professional", "2025"),
            ("CISCO", "Python Essentials 1", ""),
            ("CISCO", "C Essentials 1", ""),
            ("MICROSOFT", "Power BI", ""),
            ("NVIDIA", "Getting Started with AI on Jetson Nano", ""),
            ("ANTHROPIC", "Claude Code in Action", "")]
    b = [accent_bar(32, 34, 252, t), label(60, 56, "Certifications", t),
         text(856, 56, "8 COMPLETED", 11.5, t["faint"], 600, MONO, anchor="end")]
    for i, (code, name, when) in enumerate(rows):
        x = 60 + (i % 2) * 408
        y = 104 + (i // 2) * 52
        c, w = chip(x, y - 18, code, t, mono=True)
        b.append(c)
        b.append(text(x + w + 16, y, name, 14, t["text"], 600))
        if when:
            b.append(text(x + w + 16, y + 20, when, 11, t["faint"], 500, MONO))
    return svg(900, 320, "\n".join(b),
               "Certifications: AZ-900, AI-900, Oracle OCI Generative AI Professional, Cisco Python Essentials 1, Cisco C Essentials 1, Microsoft Power BI, NVIDIA Getting Started with AI on Jetson Nano, Anthropic Claude Code in Action", t)


def hackathons(t):
    rows = [("Google WOW Vizag Hackathon", "2026",
             "AI/ML Developer — AI agricultural intelligence platform"),
            ("Razorpay Hackathon", "",
             "AI Recovery Agent — n8n automation for failed-payment recovery"),
            ("We Are Developers Hackathon", "",
             "Smart Tablekeeper (Dineora AI) — LLM-powered restaurant reservations"),
            ("AWS ML Hackathon", "",
             "Machine-learning project built on AWS")]
    b = [accent_bar(32, 34, 212, t), label(60, 56, "Hackathons participated", t)]
    for i, (name, when, desc) in enumerate(rows):
        y = 102 + i * 46
        b.append(f'<circle cx="68" cy="{y - 5}" r="4" fill="{t["accent"]}"/>')
        b.append(text(86, y, name + (f"  ·  {when}" if when else ""), 16, t["text"], 700))
        b.append(text(86, y + 21, desc, 13, t["muted"]))
    return svg(900, 280, "\n".join(b),
               "Hackathons participated: Google WOW Vizag Hackathon 2026, Razorpay Hackathon, We Are Developers Hackathon, AWS ML Hackathon", t)


def languages(t):
    data = [("Python", 6, "#CDF564"), ("HTML", 5, "#F573A0"),
            ("TypeScript", 5, "#7C9CFF"), ("JavaScript", 1, "#F5D76E"),
            ("C++", 1, "#9B8CFF"), ("Kotlin", 1, "#C792EA"),
            ("Jupyter", 1, "#F08C4A")]
    b = [label(44, 46, "Languages by public repository", t),
         text(856, 46, "primary language · Dec 2026", 11.5, t["faint"], 500, MONO, anchor="end")]
    total = sum(n for _, n, _ in data)
    x = 44
    for name, n, color in data:
        w = 812 * n / total
        b.append(f'<rect x="{x:.1f}" y="66" width="{max(w - 3, 4):.1f}" height="16" rx="8" fill="{color}"/>')
        x += w
    x = 44
    for name, n, color in data:
        b.append(f'<circle cx="{x + 5}" cy="112" r="5" fill="{color}"/>')
        s = f"{name} {n}"
        b.append(text(x + 16, 117, s, 13, t["text"], 600))
        x += 30 + len(s) * 8.2
    b.append(text(44, 148, "20 public repos with a detected primary language. Python leads — ML first, web close behind.",
                  13, t["muted"]))
    return svg(900, 172, "\n".join(b),
               "Languages by public repository: Python 6, HTML 5, TypeScript 5, JavaScript 1, C++ 1, Kotlin 1, Jupyter 1", t)


def now(t):
    b = [accent_bar(32, 34, 132, t),
         text(60, 58, "NOW", 21, t["text"], 800, spacing="1"),
         text(122, 58, "currently", 15, t["muted"])]
    rows = [("FOCUS", "CardCompare — a beginner-friendly credit-card advisor for India, live and improving."),
            ("ALSO", "Preparing for remote AWS and Azure cloud internship opportunities."),
            ("LEARNING", "Azure AI App & Agent Developer (AI-103) and MERN stack, this semester.")]
    for i, (k, v) in enumerate(rows):
        y = 96 + i * 34
        b.append(label(60, y, k, t))
        b.append(text(176, y, v, 14.5, t["text"], 600))
    return svg(900, 200, "\n".join(b),
               "Now: building CardCompare, preparing for remote cloud internships, learning AI-103 and MERN", t)


def education(t):
    b = [accent_bar(28, 30, 150, t), label(52, 48, "Education", t),
         text(52, 92, "Aditya University", 24, t["text"], 800),
         text(52, 120, "BTech · Artificial Intelligence &", 15, t["muted"]),
         text(52, 142, "Machine Learning", 15, t["muted"]),
         text(52, 178, "2025 — 2029 · Surampalem, AP", 12.5, t["faint"], 600, MONO)]
    return svg(450, 210, "\n".join(b),
               "Education: BTech AI and ML at Aditya University, 2025 to 2029", t)


def open_to(t):
    b = [accent_bar(28, 30, 150, t), label(52, 48, "Open to", t)]
    rows = ["Remote cloud internships — AWS / Azure",
            "AI/ML & applied-AI internships",
            "Websites for local businesses"]
    for i, r in enumerate(rows):
        y = 92 + i * 40
        b.append(f'<circle cx="60" cy="{y - 5}" r="4" fill="{t["accent"]}"/>')
        b.append(text(76, y, r, 15, t["text"], 600))
    b.append(text(52, 192, "Available for remote opportunities.", 12.5, t["muted"]))
    return svg(450, 210, "\n".join(b),
               "Open to remote cloud and AI internships, and websites for local businesses", t)


def heading(t, word, sub):
    b = [text(44, 62, word, 34, t["text"], 800, spacing="-0.5"),
         text(856, 62, sub, 13, t["faint"], 600, MONO, anchor="end"),
         f'<rect x="44" y="78" width="64" height="5" rx="2.5" fill="{t["accent"]}"/>']
    return svg(900, 104, "\n".join(b), word, t)


PROJECTS = [
    ("cardcompare", "CardCompare", "LIVE · JAVASCRIPT",
     ["Beginner-friendly credit-card advisor for India.",
      "430 cards listed, 37 scored, no CIBIL — one honest",
      "formula: rewards − fee − interest."],
     "cardcompare-nine.vercel.app"),
    ("bhoomidrishti", "BhoomiDrishti ML", "PYTHON · JUPYTER",
     ["Land & project risk intelligence: EDA, feature",
      "engineering, ML prediction, and explainable",
      "risk factors for better decisions."],
     "github.com/kailashpachipala/BhoomiDrishti-ML"),
    ("terratwin", "TerraTwin", "TYPESCRIPT · GIS",
     ["Geospatial & 3D intelligence platform — polygon",
      "processing, terrain / heightmap concepts, and",
      "geographic computation."],
     "github.com/kailashpachipala/terra-twin"),
    ("healthy-nation", "Healthy Nation", "HTML · KOTLIN",
     ["AI-powered healthcare ecosystem concept,",
      "connecting intelligent technology with real",
      "healthcare workflows."],
     "github.com/kailashpachipala/healthy-nation"),
    ("remote-console", "Remote Console", "HTML · WEB",
     ["Browser console to control PCs, Macs and laptops",
      "on the same Wi-Fi — PIN / QR connect, no app",
      "install on the controlling device."],
     "github.com/kailashpachipala/remote-console"),
    ("azure-projects", "Azure Projects", "AZURE · CLOUD",
     ["Contoso ERP architecture, Azure Design",
      "Playground app, and virtual-machine project",
      "notes — hands-on cloud architecture practice."],
     "github.com/kailashpachipala/Azure-projects"),
]


def project(t, name, tag, lines, foot):
    b = [label(32, 44, tag, t),
         text(32, 84, name, 26, t["text"], 800)]
    for i, ln in enumerate(lines):
        b.append(text(32, 116 + i * 23, ln, 13.5, t["muted"]))
    b.append(text(32, 204, foot + "  ↗", 11.5, t["faint"], 600, MONO))
    b.append(f'<rect x="32" y="18" width="44" height="5" rx="2.5" fill="{t["accent"]}"/>')
    return svg(450, 228, "\n".join(b), f"{name}: {' '.join(lines)}", t)


def shipped(t):
    rows = [("18 Dec 2026", "cardcompare", "credit-card advisor, live"),
            ("15 Dec 2026", "AI-103-", "Azure AI app & agent developer learning"),
            ("14 Dec 2026", "mern_stack-frontend", "MERN stack frontend practice"),
            ("07 Dec 2026", "Azure-projects", "Azure architecture & VM notes"),
            ("01 Dec 2026", "remote-console", "web remote for PCs on the same Wi-Fi")]
    b = [label(44, 46, "Recently updated public repos", t)]
    for i, (when, repo, desc) in enumerate(rows):
        y = 86 + i * 36
        b.append(text(44, y, when, 12, t["faint"], 600, MONO))
        b.append(text(180, y, repo, 15, t["text"], 700, MONO))
        b.append(text(470, y, desc, 13.5, t["muted"]))
    return svg(900, 276, "\n".join(b), "Recently updated public repositories", t)


def stack(t):
    groups = [("LANGUAGES", ["Python", "TypeScript", "JavaScript", "SQL", "C++"]),
              ("AI / ML", ["Pandas", "NumPy", "scikit-learn", "Jupyter", "Streamlit"]),
              ("BUILD", ["FastAPI", "Flutter", "Firebase", "HTML / CSS", "MERN"]),
              ("CLOUD & TOOLS", ["Azure", "AWS", "Vercel", "Git", "GitHub", "VS Code"])]
    b = [label(44, 46, "Tech stack", t)]
    y = 66
    for name, items in groups:
        b.append(label(44, y + 18, name, t))
        x = 190
        for it in items:
            c, w = chip(x, y, it, t)
            b.append(c)
            x += w + 10
        y += 42
    return svg(900, 252, "\n".join(b),
               "Tech stack: Python, TypeScript, JavaScript, SQL, C++, Pandas, NumPy, scikit-learn, Jupyter, Streamlit, FastAPI, Flutter, Firebase, HTML/CSS, MERN, Azure, AWS, Vercel, Git, GitHub, VS Code", t)


def social(t, name, handle):
    b = [text(112, 62, name, 19, t["text"], 800, anchor="middle"),
         text(112, 88, handle, 11, t["faint"], 600, MONO, anchor="middle"),
         f'<rect x="97" y="104" width="30" height="4" rx="2" fill="{t["accent"]}"/>']
    return svg(225, 128, "\n".join(b), f"{name}: {handle}", t)


def cta(t):
    b = [text(450, 74, "Let's build something together", 36, t["text"], 800, anchor="middle", spacing="-0.5"),
         text(450, 108, "Open to remote cloud & AI internships — and websites for local businesses.",
              15, t["muted"], anchor="middle"),
         f'<rect x="418" y="128" width="64" height="5" rx="2.5" fill="{t["accent"]}"/>']
    return svg(900, 168, "\n".join(b), "Let's build something together", t)


def button(t, s):
    b = [f'<rect x="0.5" y="0.5" width="299" height="63" rx="16" fill="{t["accent"]}"/>',
         text(150, 40, s, 16, t["accent_text"], 800, anchor="middle")]
    return svg(300, 64, "\n".join(b), s, t)


def main():
    hero()
    for theme_name, t in THEMES.items():
        s = f"-{theme_name}.svg"
        save("stats" + s, stats(t))
        save("certs" + s, certs(t))
        save("hackathons" + s, hackathons(t))
        save("languages" + s, languages(t))
        save("now" + s, now(t))
        save("education" + s, education(t))
        save("open-to" + s, open_to(t))
        save("h-projects" + s, heading(t, "Featured projects", "PROOF OF WORK"))
        for slug, name, tag, lines, foot in PROJECTS:
            save(f"project-{slug}" + s, project(t, name, tag, lines, foot))
        save("shipped" + s, shipped(t))
        save("stack" + s, stack(t))
        save("h-connect" + s, heading(t, "Connect", "FIND ME"))
        save("social-portfolio" + s, social(t, "Portfolio", "vercel.app"))
        save("social-linkedin" + s, social(t, "LinkedIn", "kailash-pachipala"))
        save("social-instagram" + s, social(t, "Instagram", "@kailash_0_3_6_9"))
        save("social-github" + s, social(t, "GitHub", "@kailashpachipala"))
        save("cta" + s, cta(t))
        save("btn-linkedin" + s, button(t, "Message me on LinkedIn"))
        save("btn-portfolio" + s, button(t, "See my portfolio"))
        save("btn-repos" + s, button(t, "Browse repositories"))


if __name__ == "__main__":
    main()
