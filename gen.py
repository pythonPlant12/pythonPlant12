import base64
from html import escape

AVATAR = base64.b64encode(open("avatar_small.jpg", "rb").read()).decode()
W = 62           # characters per info line
X = 330          # left edge of the info column
LH = 21          # line height

THEMES = {
    "dark":  dict(bg="#0d1117", border="#30363d", head="#58a6ff", key="#ffa657",
                  dots="#484f58", val="#c9d1d9", add="#3fb950", rem="#f85149", ring="#30363d"),
    "light": dict(bg="#f6f8fa", border="#d0d7de", head="#0550ae", key="#953800",
                  dots="#afb8c1", val="#24292f", add="#1a7f37", rem="#cf222e", ring="#d0d7de"),
}

def span(color, text):
    return f'<tspan fill="{color}">{escape(text)}</tspan>'

def header(t, title, first=False):
    label = f"{title} " if first else f"─ {title} "
    return [span(t["head"], label), span(t["dots"], "─" * (W - len(label)))]

def pair(t, key, value, width=W):
    k = f"{key}: "
    dots = width - len(k) - len(value) - 1
    return [span(t["key"], k), span(t["dots"], "." * dots + " "), span(t["val"], value)]

def double(t, k1, v1, k2, v2):
    left = 30
    return pair(t, k1, v1, left) + [span(t["dots"], " | ")] + pair(t, k2, v2, W - left - 3)

def build(name):
    t = THEMES[name]
    rows = [
        header(t, "pythonplant12@github", first=True),
        None,
        pair(t, "OS", "macOS, Linux"),
        pair(t, "Uptime", "4 years, 6 months, 21 days"),
        pair(t, "Host", "Madrid, Spain"),
        pair(t, "Kernel", "Fullstack Engineer"),
        pair(t, "IDE", "Neovim (LazyVim), Claude Code"),
        None,
        pair(t, "Languages.Programming", "Python, Rust, TypeScript"),
        pair(t, "Languages.Frontend", "Vue 3, Nuxt, Angular, Tailwind"),
        pair(t, "Languages.Backend", "Django, DRF, Axum, Tokio"),
        pair(t, "Realtime", "WebRTC, WebSockets, Kafka"),
        pair(t, "DevOps", "Docker, Kubernetes, AWS, Nginx"),
        pair(t, "Databases", "PostgreSQL, Redis, MySQL"),
        None,
        header(t, "Contact"),
        pair(t, "Email", "pythonplant12@gmail.com"),
        pair(t, "LinkedIn", "in/nikita-lutsai-76a1ba152"),
        pair(t, "Medium", "@nikitalutsai"),
        None,
        header(t, "GitHub Stats"),
        double(t, "Repos", "62 {Contributed: 1}", "Stars", "5"),
        double(t, "Commits", "1,033", "Followers", "18"),
        [span(t["key"], "Lines of Code: "), span(t["val"], "5,421,115"),
         span(t["dots"], " ( "), span(t["add"], "9,231,725++"),
         span(t["dots"], ", "), span(t["rem"], "3,810,610--"), span(t["dots"], " )")],
    ]
    top = 42
    height = top + (len(rows) - 1) * LH + 32
    cy, r = height / 2, 135
    out = [
        f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" '
        f'width="840" height="{height}" viewBox="0 0 840 {height}" '
        f'font-family="Consolas, Menlo, monospace" font-size="13px">',
        f'<defs><clipPath id="avatar"><circle cx="165" cy="{cy}" r="{r}"/></clipPath></defs>',
        f'<rect x="0.5" y="0.5" width="839" height="{height-1}" rx="10" fill="{t["bg"]}" stroke="{t["border"]}"/>',
        f'<image x="{165-r}" y="{cy-r}" width="{2*r}" height="{2*r}" clip-path="url(#avatar)" '
        f'preserveAspectRatio="xMidYMid slice" href="data:image/jpeg;base64,{AVATAR}" '
        f'xlink:href="data:image/jpeg;base64,{AVATAR}"/>',
        f'<circle cx="165" cy="{cy}" r="{r}" fill="none" stroke="{t["ring"]}" stroke-width="3"/>',
    ]
    for i, row in enumerate(rows):
        if row:
            out.append(f'<text x="{X}" y="{top + i*LH}" xml:space="preserve">{"".join(row)}</text>')
    out.append("</svg>\n")
    open(f"out/{name}_mode.svg", "w").write("\n".join(out))

for n in THEMES:
    build(n)
