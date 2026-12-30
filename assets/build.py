"""README の動く画像を作る。使い方: python3 assets/build.py"""
import html
import random
import re
from pathlib import Path

OUT = Path(__file__).parent
W = 846
BG, PANEL, LINE = "#020503", "#031008", "#14502c"
RED = "#ff3b4e"
GLOW, GREEN, MID, DEEP = "#d8ffe4", "#39ff88", "#22b862", "#0e6a36"
MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,'DejaVu Sans Mono',monospace"
CALM = "@media (prefers-reduced-motion:reduce){*{animation:none!important}}"

FONT = {
    "R": ["11110", "10001", "10001", "11110", "10100", "10010", "10001"],
    "E": ["11111", "10000", "10000", "11110", "10000", "10000", "11111"],
    "D": ["11110", "10001", "10001", "10001", "10001", "10001", "11110"],
    "A": ["01110", "10001", "10001", "11111", "10001", "10001", "10001"],
    "B": ["11110", "10001", "10001", "11110", "10001", "10001", "11110"],
    "I": ["11111", "00100", "00100", "00100", "00100", "00100", "11111"],
    "T": ["11111", "00100", "00100", "00100", "00100", "00100", "00100"],
    "6": ["01110", "10000", "10000", "11110", "10001", "10001", "01110"],
    "0": ["01110", "10001", "10011", "10101", "11001", "10001", "01110"],
}

# 似顔絵。1 文字が 1 つの点で、文字は PALETTE の色の番号（36 進数）
PORTRAIT = [
    "............................................................",
    "............................................................",
    "............................5777............................",
    ".....................779977777555337........................",
    "...................777999999999753335.......................",
    ".................979977777797532200007......................",
    "................779955537997797532200037....................",
    "...............777953355553333332200000379..................",
    "..............77775323200023557753322002599.................",
    ".............7555332000233579799753232005999................",
    "............955522202355777753223333330039799...............",
    "............5532003355555555553222255302379799..............",
    "...........735300533333200000002335773005799799.............",
    "...........353023223220000000002579995202977577.............",
    "..........53302302220255777777778acca72025777577............",
    "..........332052020025998aaaaccddeggec7223575573............",
    "..........2303500002598accdegjlnmmnnmgc7225555555...........",
    ".........522070000279acdegjopsusssuuupea502355353...........",
    ".........32225000278cdehjosuwwxxwxxxxujd920235353...........",
    ".........3323200039cdhmoqsuwxxxxxxzzxxqea30025333...........",
    ".........233500007adhqsuwwxxxxxxzzzzzzuhc70023323...........",
    ".........232200029cequuxxxzzxzxzzzzzzzwod92023222...........",
    ".........23200005aemuwwwwxzzzxzzzzzxxzxuga3002223...........",
    ".........23200009cgnuwwuuuwxxxxxxwwxxxxrgc7202223...........",
    ".........3220025addf8668apsuuwuuuspa6668cc9502223...........",
    ".........522202986668ccaa6hoqqqqmg6aaaca664502223...........",
    "..........222229cdirwwsheddemomheddejrwwnda922025...........",
    "..........322257cia11111ajgemqohghma11111ac92203............",
    "..........920289cfckv00vchhhqxwqhjjckv00vcda7225............",
    "..........a303dcacedk11kegmotzztohegdk11kgcda307............",
    "..........c525ghddegiigehpuqtzzwtsnjgigieddgd32.............",
    "...........727gmmmjhgeeeqwwttzzwtwsjeegggjjjf33.............",
    "...........737gnppppoqpuuwwttzzwuuuqommnnpprf55.............",
    "...........977gnpsssuuuuuwutuzzxwutqqqqppssrf59.............",
    "...........c99fnpssuuuwwwuttwzzxuttttqquqssrf7a.............",
    "............c9flpssuuuwwwqhqwzzxuoqttuuuusrnfa..............",
    "............fcflnpstutttoeotwzzxumhttttuspnlfd..............",
    ".............eflnpqsttqoeetuwxxxwwhotttsqplif...............",
    ".............iiilnppqqoheeoosutspuhmoqqqoniik...............",
    "...............illnnoojehedacjgccjhmmommmlii................",
    "...............klllnmhhhmhdcccccadoommjjiiik................",
    "...............kllljjhhmnnjgecddehpqomhgiii.................",
    "................klljjjjlnrrnhdgilnnlljhggik.................",
    "................kllljjiiiljhhgghjjgfgiggiik.................",
    ".................klljjifaccddeeeffcacfggii..................",
    ".................kiljjhddaaaaaaaaaaccdggik..................",
    "..................kiihgghheeeeeeeeggedfgf...................",
    "..................kifgggjjgeedddegghggfffy..................",
    "..................9iffgghhhgdccdeghhggfff9b.................",
    "..................98fffhhhhhhhhhhhhggfff87by................",
    "..................988ffghhhmjhjhhhggfdd887by................",
    "..................98888fggghgghgggffd66887byb...............",
    "..................9888888fffffffddd6668889byb...............",
    ".................yb88888866666666666668861byb...............",
    "................byb48888866666666666666649bybyb.............",
    "..............bybyb54888888666666666666615bybybyby..........",
    "............bybybyby446688888886666666441ybybybybyby........",
    "..........bybybybybyb1466688888666666441bybybybybybyby......",
    "........bybybybybybyb3146668888666664413bybybybybybybyby....",
    "......bybybybybybybyby61466888866664416ybybybybybybybybyby..",
]
PALETTE = """
29282c 3b2923 323035 39373c 4d372e 424045 584137 4c4a4f 634a3e 59565b 855646 4c72ac
9e6c56 b57e64 ca886a bd8e7a d09678 dc9b77 d19f8a e0a281 c6aba5 e0a98e e8a882 e8af8f
f2ad85 f4b691 fab58b f0b99a fdbd96 ffbd90 ffc59a e2d6cc ffcea4 ffd9b0 e2eaf4 ffe4bd
""".split()

HORSE = [
    "...............hh...",
    "..............hbbb..",
    ".............hbbkbb.",
    "............hbbbbbbb",
    "h..........hbbbb.bb.",
    "hh.bbbbbbbbbbbbb....",
    ".hbbbbbbbbbbbbb.....",
    ".hbbbbbbbbbbbbb.....",
    "..bbbbbbbbbbbb......",
]
LEGS = [
    ["..bb.bb....bb.bb....", ".bb...bb..bb...bb...", "bb.....b..b.....bb.."],
    ["...bbbb....bbbb.....", "....bbb....bbb......", "....b.b....b.b......"],
]
COAT = {"b": GREEN, "h": MID, "k": BG}

GLYPHS = "ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789♪♯♭"
WORDS = ["DOOON", "SHUTTO", "POWAAN", "GOHAN", "JAAAN", "AJIMI"]
RAIN_CSS = "@keyframes fall{from{transform:translateY(var(--a))}to{transform:translateY(var(--b))}}.fall{animation:fall linear infinite}"


def dots(rows, size, ink, x=0, y=0, round_=False):
    parts = []
    for r, row in enumerate(rows):
        for c, key in enumerate(row):
            if key not in ink:
                continue
            px, py = x + c * size, y + r * size
            if round_:
                parts.append(f'<circle cx="{px + size / 2:g}" cy="{py + size / 2:g}" r="{size * .43:g}" fill="{ink[key]}"/>')
            else:
                parts.append(f'<rect x="{px:g}" y="{py:g}" width="{size}" height="{size}" fill="{ink[key]}"/>')
    return "".join(parts)


def portrait(size, x, y, tint):
    groups = {}
    for r, row in enumerate(PORTRAIT):
        for c, key in enumerate(row):
            if key != ".":
                groups.setdefault(int(key, 36), []).append(f"M{x + (c + .5) * size:.1f} {y + (r + .5) * size:.1f}h0")
    return "".join(f'<path d="{"".join(at)}" stroke="{tint(PALETTE[i])}"/>' for i, at in sorted(groups.items()))


def phosphor(color):
    """色の明るさだけを残して、画面の緑に置き換える。"""
    r, g, b = (int(color[i:i + 2], 16) for i in (0, 2, 4))
    light = min(1, (.3 * r + .59 * g + .11 * b) / 215)
    stops = ((4, 26, 14), (14, 106, 54), (57, 255, 136), (216, 255, 228))
    at = min(2.999, light ** 1.1 * 3)
    low, high = stops[int(at)], stops[int(at) + 1]
    return "#" + "".join(f"{round(p + (q - p) * (at % 1)):02x}" for p, q in zip(low, high))


def svg(height, label, css, body):
    # 外側まで黒で塗り、画像を縦に並べたときに 1 枚の画面に見えるようにする
    w, h = W + 24, height + 16
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-12 -8 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{label}">'
            f'<style>text{{font-family:{MONO}}}{css}{CALM}</style><rect x="-12" y="-8" width="{w}" height="{h}" fill="{BG}"/>{body}</svg>\n')


def rain(height, seed, density=1):
    """上から降ってくる文字の列。ところどころに擬音とごはんが混ざる。"""
    rnd = random.Random(seed)
    out = ['<defs><linearGradient id="haze" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#22b862" stop-opacity="0"/>'
           '<stop offset=".6" stop-color="#22b862" stop-opacity=".2"/><stop offset="1" stop-color="#22b862" stop-opacity="0"/></linearGradient>'
           f'<clipPath id="screen"><rect x="2" y="42" width="{W - 4}" height="{height - 44}" rx="10"/></clipPath></defs><g clip-path="url(#screen)">']
    for _ in range(9):
        out.append(f'<rect x="{rnd.randrange(0, W - 40)}" y="{rnd.randrange(0, height // 2)}" width="{rnd.randrange(18, 44)}" height="{rnd.randrange(height // 3, height)}" fill="url(#haze)"/>')
    step, cols = 17, W // 18
    for c in range(cols):
        if rnd.random() > density:
            continue
        n = rnd.randrange(7, 17)
        chars = [rnd.choice(GLYPHS) for _ in range(n)]
        if c % 6 == 2:
            word = WORDS[(c // 6) % len(WORDS)]
            at = rnd.randrange(0, max(1, n - len(word)))
            chars[at:at + len(word)] = word
        x, rest = 12 + c * 18, rnd.randrange(50, height - 40)
        spans = []
        for i, ch in enumerate(chars):
            head = i == len(chars) - 1
            fill = GLOW if head else (GREEN if i > n * .6 else MID if i > n * .3 else DEEP)
            spans.append(f'<tspan x="{x}" y="{rest + (i - n) * step}" fill="{fill}">{ch}</tspan>')
        speed = rnd.uniform(5, 12)
        out.append(f'<text class="fall" font-size="14" text-anchor="middle" opacity="{rnd.uniform(.45, .95):.2f}" '
                   f'style="--a:{-rest - 20}px;--b:{height - rest + (n + 1) * step}px;animation-duration:{speed:.1f}s;animation-delay:-{rnd.uniform(0, speed):.1f}s">{"".join(spans)}</text>')
    out.append("</g>")
    return "".join(out)


def window(height, title, seed, density=1):
    lights = "".join(f'<circle cx="{26 + i * 18}" cy="22" r="5.5" fill="{c}"/>' for i, c in enumerate((RED, MID, GREEN)))
    return (f'<rect x="1" y="1" width="{W - 2}" height="{height - 2}" rx="14" fill="{BG}" stroke="{LINE}" stroke-width="2"/>{rain(height, seed, density)}{lights}'
            f'<text x="{W / 2}" y="27" font-size="14" fill="{MID}" text-anchor="middle">{title}</text>')


def scan():
    h = 532
    css = RAIN_CSS + (
        "@keyframes on{from{opacity:0}}.on{animation:on .35s both}"
        "@keyframes glow{0%,12%,100%{opacity:1}6%{opacity:.35}}.glow{animation:glow 5s infinite}"
        "@keyframes sweep{0%,14%,100%{transform:translateY(0)}38%,84%{transform:translateY(266px)}}.sweep{transform:translateY(266px);animation:sweep 9s ease-in-out infinite}"
        "@keyframes live{50%{opacity:.25}}.live{animation:live 1.4s infinite}"
        "@keyframes eq{from{transform:scaleY(.15)}to{transform:scaleY(1)}}.eq{transform-box:fill-box;transform-origin:bottom;animation:eq .6s ease-in-out infinite alternate}"
    )
    body = [window(h, "redrabbit60@matrix ~ $ ./scan --profile --live", 60)]
    body.append(f'<rect x="26" y="46" width="794" height="102" rx="10" fill="{BG}" opacity=".6"/>')
    body.append(f'<g class="live"><circle cx="776" cy="22" r="4.5" fill="{RED}"/></g><text x="786" y="27" font-size="13" fill="{MID}">LIVE</text>')
    size, step = 11, 6 * 11 + 6
    left = (W - (11 * step - 17)) / 2
    for i, ch in enumerate("REDRABBIT60"):
        ink = {"1": RED if i < 3 else GREEN}
        body.append(f'<g class="on" style="animation-delay:{.12 * i:.2f}s"><g class="glow" style="animation-delay:{2 + .12 * i:.2f}s">{dots(FONT[ch], size, ink, left + i * step, 58, True)}</g></g>')
    body.append(f'<rect x="26" y="158" width="300" height="296" rx="10" fill="{PANEL}" fill-opacity=".55" stroke="{LINE}"/>')
    size = 288 / len(PORTRAIT)
    dotted = f'fill="none" stroke-width="{size * .88:.2f}" stroke-linecap="round"'
    body.append('<clipPath id="scanned"><rect class="sweep" x="26" y="-110" width="300" height="298"/></clipPath>')
    body.append(f'<g {dotted}>{portrait(size, 32, 164, phosphor)}</g>')
    body.append(f'<g clip-path="url(#scanned)"><rect x="27" y="159" width="298" height="294" rx="10" fill="{PANEL}"/><g {dotted}>{portrait(size, 32, 164, lambda color: "#" + color)}</g></g>')
    body.append(f'<defs><linearGradient id="beam" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{GREEN}" stop-opacity="0"/><stop offset=".5" stop-color="{GREEN}" stop-opacity=".55"/><stop offset="1" stop-color="{GREEN}" stop-opacity="0"/></linearGradient></defs>')
    body.append('<rect class="sweep" x="27" y="160" width="298" height="30" fill="url(#beam)"/>')
    body.append(f'<rect x="342" y="158" width="478" height="296" rx="10" fill="{PANEL}" fill-opacity=".9" stroke="{LINE}"/>')
    rows = [
        ("SPECIES", "human (ignore the username)"),
        ("JOB", "sound engineer"),
        ("HEARING", "excellent (own snoring not covered)"),
        ("FUEL", "home-cooked meals"),
        ("WEAKNESS", "three letters: N-E-W"),
        ("SKILL", "making horses run (after 52 falls)"),
        ("PILL", "took the red one (liked the color)"),
        ("VERDICT", "all clear (works on my machine)"),
    ]
    for i, (key, value) in enumerate(rows):
        y = 193 + i * 34
        color = GREEN if key == "VERDICT" else GLOW
        body.append(f'<g class="on" style="animation-delay:{1.6 + .35 * i:.2f}s"><text x="362" y="{y}" font-size="15" fill="{MID}">{key}</text><text x="450" y="{y}" font-size="15" fill="{color}">{value}</text></g>')
    n = 66
    for i in range(n):
        tall = 14 + (i * 37 % 29)
        body.append(f'<rect class="eq" style="animation-duration:{.45 + (i * 7 % 11) * .06:.2f}s;animation-delay:-{(i * 13 % 17) * .09:.2f}s" x="{26 + i * 12.06:.1f}" y="{512 - tall}" width="8" height="{tall}" rx="2" fill="{MID if i % 7 else RED}"/>')
    label = "A dot portrait is scanned under falling green letters and turns from green to full color. Job: sound engineer. Verdict: all clear, works on my machine."
    return svg(h, label, css, "".join(body))


def horse():
    h, loop, ground = 322, 14, 180
    pct = lambda s: f"{s / loop * 100:.2f}%"
    show = lambda name, a, b: (f"@keyframes {name}{{0%,{pct(a)}{{opacity:0}}{pct(a + .05)},{pct(b)}{{opacity:1}}{pct(b + .05)},100%{{opacity:0}}}}"
                               f".{name}{{opacity:0;animation:{name} {loop}s infinite}}")
    start, end = 7.4, 13.2
    css = RAIN_CSS + (
        "@keyframes a{50%{opacity:0}}@keyframes b{50%{opacity:1}}.fa{animation:a .32s steps(1) infinite}.fb{opacity:0;animation:b .32s steps(1) infinite}"
        f"@keyframes try{{0%{{transform:translateX(-130px);opacity:1}}{pct(2.2)}{{transform:translateX(250px)}}{pct(6.6)}{{transform:translateX(250px);opacity:1}}{pct(6.7)},100%{{transform:translateX(250px);opacity:0}}}}.try{{opacity:0;animation:try {loop}s linear infinite}}"
        f"@keyframes flop{{0%,{pct(2.2)}{{transform:rotate(0)}}{pct(2.5)},{pct(3.2)}{{transform:rotate(180deg)}}{pct(3.5)}{{transform:rotate(360deg)}}{pct(3.8)},{pct(4.4)}{{transform:rotate(540deg)}}{pct(4.6)}{{transform:rotate(720deg)}}{pct(4.9)},100%{{transform:rotate(900deg)}}}}.flop{{transform-box:fill-box;transform-origin:center;animation:flop {loop}s infinite}}"
        f"@keyframes run{{0%,{pct(start)}{{transform:translateX(-500px)}}{pct(end)},100%{{transform:translateX(560px)}}}}.run{{animation:run {loop}s linear infinite}}"
        f"@keyframes bump{{0%,6%,100%{{transform:scaleY(1)}}2%{{transform:scaleY(2.2)}}}}.bump{{transform-box:fill-box;transform-origin:bottom;animation:bump {loop}s infinite}}"
        + show("m1", 2.3, 3.4) + show("m2", 3.6, 4.5) + show("m3", 4.8, 6.4) + show("m4", 6.6, 7.6) + show("m5", 8.0, 13.6)
        + f"@keyframes still{{0%,100%{{opacity:0}}}}.still{{animation:still {loop}s infinite}}"
        + "@media (prefers-reduced-motion:reduce){.still{opacity:1}}"
    )
    size = 6
    body = [window(h, "horse@matrix ~ $ ./run --until-it-stops-falling", 52)]
    body.append(f'<rect x="26" y="50" width="794" height="{h - 60}" rx="10" fill="{BG}" opacity=".72"/>')
    x0 = 370
    legs = lambda x: "".join(f'<g class="{cls}">{dots(rows, size, COAT, x, ground - 18)}</g>' for cls, rows in zip(("fa", "fb"), LEGS))
    pony = lambda x: dots(HORSE, size, COAT, x, ground - 18 - 54) + legs(x)
    n = 66
    for i in range(n):
        x = 26 + i * 12.06
        passed = start + (x - (x0 - 500) - 60) / 1060 * (end - start)
        tall = 6 + (i * 37 % 9)
        body.append(f'<rect class="bump" style="animation-delay:{passed:.2f}s" x="{x:.1f}" y="{214 - tall}" width="8" height="{tall}" rx="2" fill="{MID if i % 6 else GLOW}"/>')
    body.append(f'<rect x="26" y="{ground}" width="794" height="2" fill="{LINE}"/>')
    body.append(f'<clipPath id="view"><rect x="3" y="40" width="{W - 6}" height="{ground - 38}"/></clipPath><g clip-path="url(#view)">')
    body.append(f'<g class="try"><g class="flop">{pony(0)}</g></g><g class="run">{pony(x0)}</g></g>')
    body.append(f'<rect x="{W - 332}" y="48" width="308" height="36" rx="6" fill="{BG}" opacity=".85"/>')
    say = lambda cls, text, color: f'<text class="{cls}" x="{W - 30}" y="72" font-size="20" text-anchor="end" fill="{color}">{text}</text>'
    body += [say("m1", "fall #1", RED), say("m2", "fall #2", RED), say("m3", "... fall #52", RED),
             say("m4", 'horse: "I know running."', GLOW), say("m5", "0 falls. It ran!", GREEN), say("still", "52 falls -> 0 falls", GREEN)]
    body += [line(30, 252, "Teaching a horse to run with reinforcement learning", GREEN, 19), line(30, 279, "Personal project. A 4-legged horse learns to run: Unity 6 + ML-Agents (PPO)."),
             line(30, 304, "▶ See the code and results: redrabbit60/horse-race-ml-agents", RED)]
    label = "A pixel-art horse falls 52 times, learns, and then runs all the way."
    return svg(h, label, css, "".join(body))


def line(x, y, text, color=GLOW, size=16):
    return f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}">{html.escape(text, quote=False)}</text>'


def shade(height):
    return f'<rect x="14" y="44" width="{W - 28}" height="{height - 54}" rx="10" fill="{BG}" opacity=".7"/>'


def about():
    tools = [
        ("Languages", ["C#", "C++", "Python", "JavaScript", "SQL"]),
        ("Game", ["Unity 6", "ML-Agents"]),
        ("Voice/ML", ["Style-Bert-VITS2", "PyTorch", "ONNX Runtime", "NumPy", "pandas"]),
        ("Web", ["Next.js", "Node.js", "Supabase", "Vercel"]),
    ]
    h = 318
    body = [window(h, "redrabbit60@matrix ~ $ whoami", 7, .5), shade(h)]
    body += [line(30, 78, "Sound engineer. I make game audio, and the Unity (C#) systems that play it."),
             line(30, 104, "For ~3 years, on my own: speech synthesis, reinforcement learning, LLM tools.")]
    for r, (name, items) in enumerate(tools):
        y, x = 136 + r * 43, 130
        body.append(line(30, y + 21, name, MID))
        for item in items:
            w = len(item) * 9.7 + 24
            body.append(f'<rect x="{x:g}" y="{y}" width="{w:g}" height="31" rx="6" fill="{PANEL}" stroke="{MID}"/>'
                        f'<text x="{x + w / 2:g}" y="{y + 21}" font-size="16" text-anchor="middle" fill="{GREEN}">{item}</text>')
            x += w + 10
    return svg(h, "Sound engineer. A list of the languages and tools I use.", RAIN_CSS, "".join(body))


def code():
    """README の C# のコードをそのまま読み、端末の画面にする。"""
    readme = (OUT.parent / "README.md").read_text(encoding="utf-8")
    source = re.search(r"```csharp\n(.*?)\n```", readme, re.S).group(1).split("\n")
    h, top, step = 76 + len(source) * 25, 74, 25
    css = RAIN_CSS + "@keyframes on{from{opacity:0}}.on{animation:on .25s both}@keyframes caret{50%{opacity:0}}.caret{animation:caret 1s steps(1) infinite}"
    body = [window(h, "redrabbit60@matrix ~ $ cat redrabbit60.cs", 23, .45), shade(h)]
    for i, raw in enumerate(source):
        text = raw.lstrip(" ")
        parts = []
        for part in re.findall(r'//.*|"[^"]*"|\b(?:var|new)\b|[^"/]+?(?=//|"|\b(?:var|new)\b|$)', text):
            color = MID if part.startswith("//") else GLOW if part.startswith('"') else RED if part in ("var", "new") else GREEN
            parts.append(f'<tspan fill="{color}">{html.escape(part, quote=False)}</tspan>')
        assert "".join(re.findall(r">([^<]*)<", "".join(parts))) == html.escape(text, quote=False), text
        indent = len(raw) - len(text)
        x = 30 + indent * 6 if indent <= 8 else round(54 + (indent - 4) * 9.63)
        body.append(f'<text class="on" style="animation-delay:{.12 * i:.2f}s" x="{x}" y="{top + i * step}" font-size="16" xml:space="preserve">{"".join(parts)}</text>')
    body.append(f'<rect class="caret" x="30" y="{top + len(source) * step - 15}" width="10" height="19" fill="{GREEN}"/>')
    return svg(h, "A half-joking self-introduction written in C#.", css, "".join(body))


if __name__ == "__main__":
    for name, make in (("scan.svg", scan), ("about.svg", about), ("code.svg", code), ("horse.svg", horse)):
        (OUT / name).write_text(make(), encoding="utf-8")
        print(name, (OUT / name).stat().st_size, "bytes")
