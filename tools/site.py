"""Build the website pages: index.html (home) and handoff.html (the handoff, rendered).

Run from anywhere: py -3 tools/site.py
"""
import json, pathlib, markdown

ROOT = pathlib.Path(__file__).resolve().parent.parent
data = json.loads((ROOT / "tools" / "cal5.json").read_text(encoding="utf-8"))
rows = data["rows"]

FONT = ('<link rel="preconnect" href="https://fonts.googleapis.com">'
        '<link href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@75,800;75,900;100,400;100,600&display=swap" rel="stylesheet">')

CSS = """
:root{color-scheme:light dark;--bg:light-dark(#fff,#12121c);--ink:light-dark(#14142b,#ecebff);--mute:light-dark(#5d5d78,#a6a5c4);
--line:light-dark(#e4e3f3,#2c2b44);--cell:light-dark(#f7f7fd,#1a1a29);--brand:#818BF4;--deep:light-dark(#4b4fc9,#a9b0ff);
--B:light-dark(#c9cffc,#3a428f);--I:light-dark(#ddd0fd,#55408f);--M:light-dark(#c8ecd5,#25603f);--E:light-dark(#fbdcc0,#7a4a22);--P:light-dark(#f6cde2,#7a2f57)}
*{box-sizing:border-box;min-width:0}
body{margin:0;background:var(--bg);color:var(--ink);font:17px/1.55 Archivo,system-ui,sans-serif}
a{color:var(--deep)}a:focus-visible{outline:3px solid var(--deep);outline-offset:2px}
nav{display:flex;gap:20px;flex-wrap:wrap;padding:14px max(4vw,16px);background:var(--brand);font-size:15px}
nav a{color:#fff;text-decoration:none;font-weight:600}nav a:hover{text-decoration:underline}
nav .home{font:900 20px/1 Archivo;font-stretch:75%;margin-right:auto}
.wrap{max-width:1080px;margin:0 auto;padding:0 max(4vw,16px)}
h1,h2,h3{font-family:Archivo;font-stretch:75%;font-weight:900;line-height:1.08}
"""

HOME_CSS = """
.hero{background:var(--brand);color:#fff;padding:20px 0 48px}
.hero h1{font-size:clamp(40px,7vw,76px);margin:0 0 14px;max-width:14ch}
.hero p{font-size:clamp(17px,2vw,20px);max-width:60ch;margin:0}
.figs{display:flex;flex-wrap:wrap;gap:14px 40px;margin-top:28px}
.figs b{display:block;font:900 40px/1 Archivo;font-stretch:75%}.figs span{font-size:14px}
section{padding:44px 0 8px}
h2{font-size:clamp(28px,4vw,38px);margin:0 0 18px}
.cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:14px}
.card{display:block;border:1px solid var(--line);border-radius:14px;padding:20px;background:var(--cell);text-decoration:none;color:var(--ink)}
.card:hover{border-color:var(--deep)}
.card h3{font-size:24px;margin:0 0 6px;color:var(--deep)}.card p{margin:0;font-size:15px;color:var(--mute)}
.slots{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:14px}
.slot{border-left:5px solid var(--brand);padding:4px 0 4px 16px}
.slot b{display:block;font:900 22px/1.1 Archivo;font-stretch:75%;margin-bottom:4px}
.slot p{margin:0;font-size:15px}
.pill{display:flex;flex-wrap:wrap;gap:8px;margin:0;padding:0;list-style:none}
.pill li{border-radius:999px;padding:6px 14px;font-size:15px;font-weight:600}
.next{list-style:none;margin:0;padding:0;border-top:1px solid var(--line)}
.next li{display:grid;grid-template-columns:7em 9em minmax(0,1fr);gap:12px;padding:10px 0;border-bottom:1px solid var(--line);font-size:15px}
.next .d{color:var(--mute)}
.files{columns:2 260px;padding-left:20px}
footer{margin-top:48px;padding:24px 0 40px;border-top:1px solid var(--line);color:var(--mute);font-size:14px}
@media(max-width:600px){.next li{grid-template-columns:1fr}}
"""

DOC_CSS = """
article{max-width:760px;margin:0 auto;padding:28px max(4vw,16px) 60px}
article h1{font-size:clamp(34px,5vw,52px);margin:10px 0 16px}
article h2{font-size:30px;margin:44px 0 12px;padding-top:12px;border-top:1px solid var(--line)}
article h3{font-size:22px;margin:28px 0 8px}
table{border-collapse:collapse;width:100%;font-size:15px;margin:14px 0;display:block;overflow-x:auto}
th,td{border:1px solid var(--line);padding:8px 10px;text-align:left;vertical-align:top}th{background:var(--cell)}
code{background:var(--cell);border-radius:4px;padding:1px 5px;font-size:.9em}
pre{background:var(--cell);border-radius:10px;padding:14px;overflow-x:auto}pre code{padding:0}
hr{border:0;border-top:1px solid var(--line);margin:32px 0}
"""

NAV = ('<nav aria-label="Site"><a class="home" href="index.html">8x content calendar</a>'
       '<a href="calendar.html">Calendar</a><a href="handoff.html">Handoff</a>'
       '<a href="https://github.com/avers0/8x-content-calendar-maker">GitHub</a></nav>')


def page(title, desc, css, body):
    return (f'<!DOCTYPE html>\n<html lang="en"><head><meta charset="utf-8">'
            f'<meta name="viewport" content="width=device-width,initial-scale=1">'
            f'<title>{title}</title><meta name="description" content="{desc}">{FONT}'
            f'<style>{CSS}{css}</style></head><body>{NAV}{body}</body></html>\n')


# ---------- home ----------
PILLARS = [("B", "Go viral: brands"), ("I", "Go viral: influencers"), ("M", "Earn money on LinkedIn and X"),
           ("E", "Ghostwriting / Echo"), ("P", "8x pitching itself")]
counts = {"Carousel": 0, "Motion-graphic reel": 0, "Faceless reel": 0}
for r in rows:
    for k in counts:
        if r["type"].startswith(k.split()[0]):
            counts[k] += 1
pool = len(data["pool"])

first = [r for r in rows if r["type"] != "Talking-head reel"][:6]
next_items = "".join(
    f'<li><span class="d">{r["date"]}</span><span>{r["type"]}</span><span>{r["title_hook"]}</span></li>'
    for r in first)

home = f"""
<header class="hero"><div class="wrap">
<h1>A month of Instagram, planned.</h1>
<p>The 8x.business Instagram calendar for 14 Dec 2026 to 12 Jan 2027, and the method behind it,
written so any brand can build its own.</p>
<div class="figs">
<div><b>30</b><span>days</span></div>
<div><b>2</b><span>posts a day</span></div>
<div><b>{pool}</b><span>talking-head scripts ready</span></div>
<div><b>{counts['Carousel']}</b><span>carousels</span></div>
<div><b>{counts['Motion-graphic reel']}</b><span>motion-graphic reels</span></div>
<div><b>{counts['Faceless reel']}</b><span>faceless reels</span></div>
</div></div></header>

<main class="wrap">
<section><h2>Start here</h2><div class="cards">
<a class="card" href="calendar.html"><h3>The calendar</h3><p>Every day, every slot. Switch between with and without a presenter, filter by pillar or format, open any post for its brief.</p></a>
<a class="card" href="handoff.html"><h3>The handoff</h3><p>How to build this calendar for any other brand: inputs, structure, steps, rules learned from feedback, and checks.</p></a>
<a class="card" href="https://github.com/avers0/8x-content-calendar-maker"><h3>The code</h3><p>The Python scripts that balance the pillars and write the spreadsheet, doc and JSON.</p></a>
</div></section>

<section><h2>Three slots a day, two go out</h2><div class="slots">
<div class="slot"><b>Slot 1: talking head</b><p>Picked from the ready-script list on the day. Depends on what gets shipped.</p></div>
<div class="slot"><b>Slot 2: carousel or motion graphic</b><p>An informative carousel on Tuesdays and Thursdays. A motion-graphic reel every other day.</p></div>
<div class="slot"><b>Slot 3: faceless reel</b><p>Informative how-tos: screen recordings, text over b-roll, before and after.</p></div>
</div>
<p>With a presenter, post slot 1 plus slot 2 on weekdays or slot 3 on weekends. Without one, post slots 2 and 3. The month ships either way.</p>
</section>

<section><h2>Five pillars, 12 posts each</h2><ul class="pill">
{''.join(f'<li style="background:var(--{k})">{n}</li>' for k, n in PILLARS)}
</ul><p>Counted over slots 2 and 3. The two never share a pillar on the same day, and pitching posts never land on back-to-back days.</p></section>

<section><h2>First week</h2><ul class="next">{next_items}</ul>
<p><a href="calendar.html">See the full month</a></p></section>

<section><h2>Download</h2><ul class="files">
<li><a href="8x_business_IG_calendar_14Dec-12Jan.xlsx">Spreadsheet (.xlsx)</a></li>
<li><a href="8x_business_IG_calendar_14Dec-12Jan.docx">Document (.docx)</a></li>
<li><a href="8x_business_IG_calendar_14Dec-12Jan.md">Markdown (.md)</a></li>
<li><a href="8x_business_IG_calendar_14Dec-12Jan.json">Data (.json)</a></li>
<li><a href="HANDOFF_content-calendar-maker.md">Handoff (.md)</a></li>
</ul></section>

<footer>Built for 8x.business. Plan only: post briefs still need real stats and campaign data before they go out.</footer>
</main>
"""
(ROOT / "index.html").write_text(
    page("8x content calendar", "The 8x.business Instagram content calendar and a reusable method for any brand.",
         HOME_CSS, home), encoding="utf-8")

# ---------- handoff ----------
md = (ROOT / "HANDOFF_content-calendar-maker.md").read_text(encoding="utf-8")
html = markdown.markdown(md, extensions=["tables", "fenced_code"])
(ROOT / "handoff.html").write_text(
    page("Handoff: content calendar maker", "How to build an Instagram content calendar for any brand.",
         DOC_CSS, f"<article>{html}</article>"), encoding="utf-8")
print("wrote index.html and handoff.html")
