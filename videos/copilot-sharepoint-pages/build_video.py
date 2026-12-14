"""Generate the HyperFrames project: index.html + 7 scene files.
Scene times come from the ElevenLabs word timestamps (take 1, 55.07 s)."""
import json, os, html

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "project")
TOTAL = 57.0

# (id, abs start, duration)
SCENES = [
    ("intro", 0.0, 6.8),
    ("step1", 6.8, 6.9),
    ("step2", 13.7, 8.1),
    ("step3", 21.8, 13.4),
    ("step4", 35.2, 9.5),
    ("publish", 44.7, 6.7),
    ("outro", 51.4, 5.6),
]

NAVY, INK, CREAM, GOLD, TEAL, MUTED = "#0E1A2B", "#16263D", "#F4EFE6", "#D9A441", "#1FA59A", "#8A97AA"

BASE_CSS = f"""
#root {{ position:absolute; inset:0; background:{NAVY}; font-family:Inter, sans-serif; color:{CREAM}; overflow:hidden; }}
.hdr {{ position:absolute; left:150px; top:120px; }}
.hdr .tag {{ font-size:26px; font-weight:700; letter-spacing:.18em; color:{GOLD}; }}
.hdr .ttl {{ font-size:64px; font-weight:700; letter-spacing:-.02em; margin-top:10px; }}
.win {{ position:absolute; background:#FFFFFF; border-radius:18px; box-shadow:0 30px 80px rgba(0,0,0,.45); overflow:hidden; color:#1B2533; }}
.bar {{ height:56px; background:#F1F3F6; border-bottom:1px solid #DDE2E8; display:flex; align-items:center; padding:0 22px; gap:10px; }}
.dot {{ width:13px; height:13px; border-radius:50%; background:#CBD2DB; }}
.site {{ font-size:22px; font-weight:700; margin-left:16px; color:#1B2533; }}
.cmd {{ height:64px; display:flex; align-items:center; gap:34px; padding:0 30px; border-bottom:1px solid #E6EAEF; font-size:22px; color:#3A4656; }}
.sk {{ background:#E3E8EE; border-radius:8px; }}
.cursor {{ position:absolute; width:44px; height:44px; z-index:50; }}
.ring {{ position:absolute; width:70px; height:70px; border-radius:50%; border:4px solid {TEAL}; opacity:0; z-index:49; }}
.cap {{ position:absolute; left:0; right:0; bottom:110px; text-align:center; font-size:40px; font-weight:700; color:{CREAM}; }}
.cap b {{ color:{GOLD}; }}
"""

CURSOR_SVG = '<svg viewBox="0 0 24 24" width="44" height="44"><path d="M4 2 L4 20 L9 15 L12.5 22 L15.5 20.6 L12 13.8 L19 13.8 Z" fill="#FFFFFF" stroke="#0E1A2B" stroke-width="1.4" stroke-linejoin="round"/></svg>'


def header(p, tag, title):
    return f'<div class="hdr" id="{p}-hdr"><div class="tag">{tag}</div><div class="ttl">{title}</div></div>'


def scene(sid, dur, css, body, js):
    js = js.replace('"#root > *"', '"#' + sid + '-w"')
    return f"""<template>
  <style>{BASE_CSS}{css}</style>
  <div id="root" data-composition-id="{sid}" data-width="1920" data-height="1080">
   <div id="{sid}-w" style="position:absolute;inset:0;">
{body}
   </div>
  </div>
  <script>
    const tl = gsap.timeline({{ paused: true }});
{js}
    window.__timelines["{sid}"] = tl;
  </script>
</template>
"""


def fade_in(sel, t, y=24, d=0.5):
    return f'    tl.fromTo("{sel}", {{opacity:0, y:{y}}}, {{opacity:1, y:0, duration:{d}, ease:"power3.out"}}, {t});\n'


def hdr_js(p, t=0.05):
    return fade_in(f"#{p}-hdr", t, 20, 0.45)


files = {}

# ---------- 1. intro ----------
css = f"""
#in-h1 {{ position:absolute; left:150px; top:330px; font-size:96px; font-weight:900; letter-spacing:-.03em; width:1100px; line-height:1.05; }}
#in-h2 {{ position:absolute; left:150px; top:600px; font-size:48px; font-weight:400; color:{CREAM}; }}
#in-h2 b {{ color:{GOLD}; font-weight:700; }}
#in-chip {{ position:absolute; left:150px; top:720px; padding:14px 26px; border:2px solid {TEAL}; border-radius:40px; font-size:28px; font-weight:700; color:{TEAL}; }}
#in-page {{ position:absolute; right:150px; top:210px; width:470px; height:640px; padding:28px; }}
#in-page .sk {{ position:absolute; }}
"""
blocks = [(28, 28, 414, 170, "#CFE9E6"), (28, 226, 300, 26, None), (28, 268, 380, 18, None), (28, 300, 340, 18, None),
          (28, 350, 196, 150, None), (246, 350, 196, 150, None), (28, 530, 414, 18, None), (28, 562, 300, 18, None)]
bhtml = "".join(
    f'<div class="sk" id="in-b{i}" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;{("background:" + c) if c else ""}"></div>'
    for i, (x, y, w, h, c) in enumerate(blocks))
body = f"""    <div id="in-h1">Need a SharePoint page, fast?</div>
    <div id="in-h2">Let <b>Copilot</b> write the first draft.</div>
    <div id="in-chip">4 steps · 1 minute</div>
    <div class="win" id="in-page">{bhtml}</div>"""
js = fade_in("#in-h1", 0.1, 40, 0.6)
js += fade_in("#in-page", 0.4, 40, 0.7)
js += '    tl.fromTo("#in-page .sk", {opacity:0, scaleX:0.2, transformOrigin:"left center"}, {opacity:1, scaleX:1, duration:0.35, stagger:0.22, ease:"power2.out"}, 2.4);\n'
js += fade_in("#in-h2", 2.3)
js += '    tl.fromTo("#in-chip", {opacity:0, scale:0.7}, {opacity:1, scale:1, duration:0.4, ease:"back.out(2)"}, 5.5);\n'
js += '    tl.to("#root > *", {opacity:0, duration:0.3}, 6.45);\n'
files["intro"] = scene("intro", 6.8, css, body, js)

# ---------- 2. step 1: + New > Page with Copilot ----------
css = f"""
#s1-win {{ left:560px; top:300px; width:1210px; height:640px; }}
#s1-new {{ color:{TEAL}; font-weight:700; padding:8px 14px; border-radius:8px; }}
#s1-menu {{ position:absolute; left:20px; top:124px; width:380px; background:#fff; border-radius:12px; box-shadow:0 18px 50px rgba(0,0,0,.22); border:1px solid #E1E6EC; padding:10px 0; font-size:24px; }}
#s1-menu div {{ padding:14px 26px; color:#2A3545; }}
#s1-pwc {{ font-weight:700; border-radius:8px; margin:0 8px; }}
#s1-body .sk {{ position:absolute; }}
"""
body = f"""    {header('s1', 'STEP 1', 'Start a new page')}
    <div class="win" id="s1-win">
      <div class="bar"><div class="dot"></div><div class="dot"></div><div class="dot"></div><div class="site">Team Site</div></div>
      <div class="cmd"><span id="s1-new">+ New</span><span>Page details</span><span>Analytics</span><span>Edit</span></div>
      <div id="s1-body">
        <div class="sk" style="left:30px;top:150px;width:1150px;height:200px;"></div>
        <div class="sk" style="left:30px;top:380px;width:560px;height:220px;"></div>
        <div class="sk" style="left:620px;top:380px;width:560px;height:220px;"></div>
      </div>
      <div id="s1-menu"><div>List</div><div>Document library</div><div>Page</div><div id="s1-pwc">✦ Page with Copilot</div><div>News post</div></div>
    </div>
    <div class="ring" id="s1-ring"></div>
    <div class="cursor" id="s1-cur">{CURSOR_SVG}</div>"""
js = hdr_js("s1")
js += fade_in("#s1-win", 1.0, 50, 0.6)
js += '    tl.fromTo("#s1-cur", {x:1500, y:900, opacity:0}, {x:615, y:395, opacity:1, duration:1.4, ease:"power2.inOut"}, 1.6);\n'
js += '    tl.fromTo("#s1-ring", {x:590, y:368, scale:0.4, opacity:0.9}, {scale:1.4, opacity:0, duration:0.5, ease:"power2.out"}, 3.05);\n'
js += f'    tl.fromTo("#s1-new", {{backgroundColor:"rgba(31,165,154,0)"}}, {{backgroundColor:"rgba(31,165,154,0.15)", duration:0.15}}, 3.05);\n'
js += '    tl.fromTo("#s1-menu", {opacity:0, y:-12}, {opacity:1, y:0, duration:0.3, ease:"power2.out"}, 3.15);\n'
js += '    tl.to("#s1-cur", {x:880, y:610, duration:0.8, ease:"power2.inOut"}, 4.4);\n'
js += f'    tl.fromTo("#s1-pwc", {{backgroundColor:"rgba(31,165,154,0)", color:"#2A3545"}}, {{backgroundColor:"{TEAL}", color:"#FFFFFF", duration:0.25}}, 5.3);\n'
js += '    tl.fromTo("#s1-ring", {x:855, y:585, scale:0.4, opacity:0.9}, {scale:1.4, opacity:0, duration:0.5, ease:"power2.out", immediateRender:false}, 5.3);\n'
js += '    tl.to("#root > *", {opacity:0, duration:0.3}, 6.55);\n'
files["step1"] = scene("step1", 6.9, css, body, js)

# ---------- 3. step 2: templates ----------
css = f"""
.tpl {{ position:absolute; width:440px; height:300px; background:#fff; border-radius:16px; box-shadow:0 20px 50px rgba(0,0,0,.35); color:#1B2533; }}
.tpl .lbl {{ position:absolute; left:28px; bottom:22px; font-size:30px; font-weight:700; }}
.tpl .sk {{ position:absolute; }}
#s2-blank {{ background:transparent; border:3px dashed {MUTED}; box-shadow:none; color:{CREAM}; }}
#s2-blank .lbl {{ color:{CREAM}; }}
#s2-blank .plus {{ position:absolute; left:0; right:0; top:70px; text-align:center; font-size:90px; font-weight:400; color:{MUTED}; }}
"""
tpls = [("news", "Newsletter", 150, 330, "#CFE9E6"), ("event", "Event", 630, 330, "#F3E3C3"),
        ("status", "Status update", 1110, 330, "#DCE3F5"), ("proc", "Process", 150, 670, "#E6DDF2")]
th = ""
for tid, lbl, x, y, c in tpls:
    th += (f'    <div class="tpl" id="s2-{tid}" style="left:{x}px;top:{y}px;">'
           f'<div class="sk" style="left:28px;top:26px;width:384px;height:110px;background:{c}"></div>'
           f'<div class="sk" style="left:28px;top:156px;width:250px;height:18px"></div>'
           f'<div class="sk" style="left:28px;top:186px;width:320px;height:18px"></div>'
           f'<div class="lbl">{lbl}</div></div>\n')
th += '    <div class="tpl" id="s2-blank" style="left:630px;top:670px;"><div class="plus">+</div><div class="lbl">Blank page</div></div>\n'
body = f"""    {header('s2', 'STEP 2', 'Pick a template')}
{th}"""
js = hdr_js("s2")
for sel, t in [("#s2-news", 2.2), ("#s2-event", 3.3), ("#s2-status", 3.9), ("#s2-proc", 5.15), ("#s2-blank", 7.0)]:
    js += f'    tl.fromTo("{sel}", {{opacity:0, y:40, scale:0.94}}, {{opacity:1, y:0, scale:1, duration:0.45, ease:"power3.out"}}, {t});\n'
js += '    tl.to("#root > *", {opacity:0, duration:0.3}, 7.75);\n'
files["step2"] = scene("step2", 8.1, css, body, js)

# ---------- 4. step 3: describe your page ----------
PROMPT = "Create a welcome page for new team members, based on this onboarding document."
chars = " ".join('<span style="white-space:nowrap">' + "".join(f'<span class="ch">{html.escape(c)}</span>' for c in w) + '</span>' for w in PROMPT.split(" "))
css = f"""
#s3-page {{ left:150px; top:300px; width:1020px; height:660px; }}
#s3-page .sk {{ position:absolute; }}
#s3-hero {{ position:absolute; left:30px; top:30px; width:960px; height:220px; border-radius:12px; background:linear-gradient(120deg,{TEAL},#2E6FB0); color:#fff; font-size:52px; font-weight:900; padding:60px 50px; }}
.fill {{ position:absolute; border-radius:8px; }}
#s3-panel {{ position:absolute; left:1210px; top:300px; width:560px; height:660px; background:{INK}; border:1px solid #2A3D58; border-radius:18px; padding:30px; }}
#s3-ptitle {{ font-size:28px; font-weight:700; color:{CREAM}; }}
#s3-ptitle span {{ color:{GOLD}; }}
#s3-box {{ margin-top:26px; height:300px; background:#0B1522; border:2px solid #34507A; border-radius:14px; padding:22px; font-size:30px; line-height:1.4; color:{CREAM}; }}
#s3-doc {{ margin-top:22px; display:inline-block; padding:12px 20px; border-radius:10px; background:#1E3350; font-size:24px; font-weight:700; color:{CREAM}; }}
#s3-doc b {{ color:#5B9BF0; }}
#s3-go {{ position:absolute; right:30px; bottom:30px; padding:16px 34px; border-radius:12px; background:{TEAL}; font-size:26px; font-weight:700; color:#fff; }}
.ch {{ opacity:0; }}
"""
body = f"""    {header('s3', 'STEP 3', 'Describe your page')}
    <div class="win" id="s3-page">
      <div class="sk" style="left:30px;top:30px;width:960px;height:220px;"></div>
      <div class="sk" style="left:30px;top:280px;width:460px;height:340px;"></div>
      <div class="sk" style="left:520px;top:280px;width:470px;height:340px;"></div>
      <div id="s3-hero">Welcome to the team</div>
      <div class="fill" id="s3-f1" style="left:30px;top:280px;width:460px;height:340px;background:#F6F8FA;padding:26px;">
        <div class="sk" style="position:relative;width:300px;height:28px;background:#1B2533;"></div>
        <div class="sk" style="position:relative;margin-top:24px;width:400px;height:16px;"></div>
        <div class="sk" style="position:relative;margin-top:14px;width:380px;height:16px;"></div>
        <div class="sk" style="position:relative;margin-top:14px;width:320px;height:16px;"></div>
        <div class="sk" style="position:relative;margin-top:14px;width:390px;height:16px;"></div>
      </div>
      <div class="fill" id="s3-f2" style="left:520px;top:280px;width:470px;height:340px;background:#F6F8FA;padding:26px;">
        <div class="sk" style="position:relative;width:220px;height:28px;background:#1B2533;"></div>
        <div class="sk" style="position:relative;margin-top:24px;width:410px;height:56px;background:#D5ECE9;"></div>
        <div class="sk" style="position:relative;margin-top:14px;width:410px;height:56px;background:#D5ECE9;"></div>
        <div class="sk" style="position:relative;margin-top:14px;width:410px;height:56px;background:#D5ECE9;"></div>
      </div>
    </div>
    <div id="s3-panel">
      <div id="s3-ptitle"><span>✦</span> Copilot</div>
      <div id="s3-box">{chars}</div>
      <div id="s3-doc">📄 <b>Onboarding</b>.docx</div>
      <div id="s3-go">Generate</div>
    </div>
    <div class="ring" id="s3-ring"></div>"""
js = hdr_js("s3")
js += fade_in("#s3-page", 0.5, 40, 0.6)
js += '    tl.fromTo("#s3-panel", {opacity:0, x:80}, {opacity:1, x:0, duration:0.6, ease:"power3.out"}, 1.25);\n'
js += f'    tl.fromTo("#s3-box .ch", {{opacity:0}}, {{opacity:1, duration:0.01, stagger:{4.3/len(PROMPT.replace(" ","")):.4f}}}, 5.0);\n'
js += '    tl.fromTo("#s3-doc", {opacity:0, scale:0.6}, {opacity:1, scale:1, duration:0.4, ease:"back.out(2)"}, 9.85);\n'
js += '    tl.fromTo("#s3-ring", {x:1665, y:885, scale:0.4, opacity:0.9}, {scale:1.5, opacity:0, duration:0.5, ease:"power2.out"}, 10.9);\n'
js += '    tl.fromTo("#s3-go", {scale:1}, {scale:0.93, duration:0.12, yoyo:true, repeat:1}, 10.9);\n'
js += '    tl.fromTo("#s3-hero", {opacity:0, y:20}, {opacity:1, y:0, duration:0.5, ease:"power2.out"}, 11.4);\n'
js += '    tl.fromTo("#s3-f1", {opacity:0, y:20}, {opacity:1, y:0, duration:0.5, ease:"power2.out"}, 11.9);\n'
js += '    tl.fromTo("#s3-f2", {opacity:0, y:20}, {opacity:1, y:0, duration:0.5, ease:"power2.out"}, 12.35);\n'
js += '    tl.to("#root > *", {opacity:0, duration:0.3}, 13.05);\n'
files["step3"] = scene("step3", 13.4, css, body, js)

# ---------- 5. step 4: review & refine ----------
css = f"""
#s4-page {{ left:150px; top:300px; width:1100px; height:660px; }}
#s4-hero {{ position:absolute; left:30px; top:30px; width:1040px; height:180px; border-radius:12px; background:linear-gradient(120deg,{TEAL},#2E6FB0); color:#fff; font-size:46px; font-weight:900; padding:56px 46px; }}
#s4-sec {{ position:absolute; left:30px; top:240px; width:560px; height:390px; border-radius:12px; padding:26px; border:3px solid transparent; }}
#s4-sec .l {{ position:relative; height:16px; margin-top:16px; background:#E3E8EE; border-radius:8px; }}
#s4-img {{ position:absolute; left:620px; top:240px; width:450px; height:390px; border-radius:12px; overflow:hidden; }}
#s4-img div {{ position:absolute; inset:0; }}
#s4-imgA {{ background:linear-gradient(160deg,#9AA8BA,#5E6B7D); }}
#s4-imgB {{ background:linear-gradient(160deg,{GOLD},#C2553A); }}
#s4-imgB span {{ position:absolute; left:150px; top:120px; width:150px; height:150px; border-radius:50%; background:rgba(255,255,255,.55); }}
#s4-cap {{ bottom:40px; }}
#s4-tools {{ position:absolute; left:1300px; top:300px; width:470px; }}
.tool {{ background:{INK}; border:1px solid #2A3D58; border-radius:16px; padding:24px 28px; margin-bottom:22px; font-size:28px; font-weight:700; }}
.tool .k {{ color:{GOLD}; font-size:20px; letter-spacing:.14em; display:block; margin-bottom:12px; }}
.pills {{ display:flex; gap:12px; }}
.pill {{ padding:10px 18px; border-radius:30px; border:2px solid #3B5376; font-size:22px; font-weight:700; color:{MUTED}; }}
"""
lines_a = "".join(f'<div class="l la" style="width:{w}px"></div>' for w in (480, 440, 500, 360, 470, 420))
lines_b = "".join(f'<div class="l lb" style="width:{w}px;background:#CFE9E6"></div>' for w in (500, 380, 460, 490, 330, 450))
body = f"""    {header('s4', 'STEP 4', 'Review and refine')}
    <div class="win" id="s4-page">
      <div id="s4-hero">Welcome to the team</div>
      <div id="s4-sec"><div class="sk" style="width:280px;height:28px;background:#1B2533;"></div><div id="s4-la">{lines_a}</div><div id="s4-lb" style="position:absolute;left:26px;top:54px;">{lines_b}</div></div>
      <div id="s4-img"><div id="s4-imgA"></div><div id="s4-imgB"><span></span></div></div>
    </div>
    <div id="s4-tools">
      <div class="tool" id="s4-t1"><span class="k">SECTION</span>✦ Rewrite</div>
      <div class="tool" id="s4-t2"><span class="k">TONE</span><div class="pills"><span class="pill" id="s4-p1">Formal</span><span class="pill" id="s4-p2">Friendly</span><span class="pill" id="s4-p3">Concise</span></div></div>
      <div class="tool" id="s4-t3"><span class="k">IMAGE</span>↻ Swap image</div>
    </div>
    <div class="cap" id="s4-cap">Copilot drafts. <b>You edit.</b></div>"""
js = hdr_js("s4")
js += fade_in("#s4-page", 0.3, 40, 0.6)
js += '    tl.fromTo("#s4-lb", {opacity:0}, {opacity:0, duration:0.01}, 0);\n'
js += '    tl.fromTo("#s4-t1", {opacity:0, x:60}, {opacity:1, x:0, duration:0.4, ease:"power3.out"}, 2.4);\n'
js += f'    tl.fromTo("#s4-sec", {{borderColor:"rgba(31,165,154,0)"}}, {{borderColor:"{TEAL}", duration:0.25}}, 2.5);\n'
js += '    tl.to("#s4-la", {opacity:0, duration:0.3}, 3.0);\n'
js += '    tl.to("#s4-lb", {opacity:1, duration:0.4}, 3.2);\n'
js += '    tl.fromTo("#s4-t2", {opacity:0, x:60}, {opacity:1, x:0, duration:0.4, ease:"power3.out"}, 3.75);\n'
js += f'    tl.fromTo("#s4-p1", {{backgroundColor:"rgba(31,165,154,1)", color:"#FFFFFF"}}, {{backgroundColor:"rgba(31,165,154,0)", color:"{MUTED}", duration:0.25}}, 4.4);\n'
js += f'    tl.fromTo("#s4-p2", {{backgroundColor:"rgba(31,165,154,0)", color:"{MUTED}"}}, {{backgroundColor:"rgba(31,165,154,1)", color:"#FFFFFF", duration:0.25}}, 4.4);\n'
js += f'    tl.to("#s4-sec", {{borderColor:"rgba(31,165,154,0)", duration:0.3}}, 4.8);\n'
js += '    tl.fromTo("#s4-t3", {opacity:0, x:60}, {opacity:1, x:0, duration:0.4, ease:"power3.out"}, 4.85);\n'
js += '    tl.fromTo("#s4-imgB", {opacity:0, scale:1.15}, {opacity:1, scale:1, duration:0.6, ease:"power2.out"}, 5.3);\n'
js += fade_in("#s4-cap", 8.0, 20, 0.4)
js += '    tl.to("#root > *", {opacity:0, duration:0.3}, 9.15);\n'
files["step4"] = scene("step4", 9.5, css, body, js)

# ---------- 6. preview & publish ----------
css = f"""
#s5-win {{ left:360px; top:300px; width:1200px; height:640px; }}
#s5-top {{ height:80px; display:flex; align-items:center; justify-content:space-between; padding:0 30px; border-bottom:1px solid #E6EAEF; }}
#s5-badge {{ position:relative; width:200px; height:44px; }}
#s5-badge div {{ position:absolute; left:0; top:0; padding:8px 20px; border-radius:24px; font-size:22px; font-weight:700; }}
#s5-draft {{ background:#FFF1D6; color:#8A5A00; }}
#s5-pub {{ background:#D8F3E8; color:#0F7A4F; }}
#s5-btn {{ padding:12px 34px; border-radius:10px; background:{TEAL}; color:#fff; font-size:26px; font-weight:700; }}
#s5-prev {{ padding:12px 28px; border-radius:10px; border:2px solid #C9D1DB; color:#3A4656; font-size:24px; font-weight:700; margin-right:16px; }}
#s5-hero {{ position:absolute; left:30px; top:110px; width:1140px; height:200px; border-radius:12px; background:linear-gradient(120deg,{TEAL},#2E6FB0); color:#fff; font-size:50px; font-weight:900; padding:64px 50px; }}
#s5-win .sk {{ position:absolute; }}
#s5-cap {{ bottom:60px; font-size:34px; font-weight:400; }}
"""
body = f"""    {header('s5', 'FINALLY', 'Preview, then publish')}
    <div class="win" id="s5-win">
      <div id="s5-top"><div id="s5-badge"><div id="s5-draft">● Draft</div><div id="s5-pub">✓ Published</div></div><div style="display:flex"><span id="s5-prev">Preview</span><span id="s5-btn">Publish</span></div></div>
      <div id="s5-hero">Welcome to the team</div>
      <div class="sk" style="left:30px;top:340px;width:560px;height:260px;"></div>
      <div class="sk" style="left:610px;top:340px;width:560px;height:260px;"></div>
    </div>
    <div class="ring" id="s5-ring"></div>
    <div class="cursor" id="s5-cur">{CURSOR_SVG}</div>
    <div class="cap" id="s5-cap">Until you publish, it stays an unpublished <b>draft</b>.</div>"""
js = hdr_js("s5")
js += fade_in("#s5-win", 0.3, 40, 0.6)
js += '    tl.fromTo("#s5-pub", {opacity:0}, {opacity:0, duration:0.01}, 0);\n'
js += '    tl.fromTo("#s5-prev", {backgroundColor:"rgba(201,209,219,0)"}, {backgroundColor:"rgba(201,209,219,0.6)", duration:0.2, yoyo:true, repeat:1}, 1.05);\n'
js += '    tl.fromTo("#s5-win", {scale:1}, {scale:0.96, duration:1.2, ease:"power2.inOut"}, 1.1);\n'
js += '    tl.fromTo("#s5-cur", {x:1100, y:950, opacity:0}, {x:1475, y:350, opacity:1, duration:1.0, ease:"power2.inOut"}, 1.9);\n'
js += '    tl.fromTo("#s5-ring", {x:1455, y:330, scale:0.4, opacity:0.9}, {scale:1.5, opacity:0, duration:0.5, ease:"power2.out"}, 2.95);\n'
js += '    tl.fromTo("#s5-btn", {scale:1}, {scale:0.92, duration:0.1, yoyo:true, repeat:1}, 2.95);\n'
js += '    tl.to("#s5-draft", {opacity:0, duration:0.2}, 3.05);\n'
js += '    tl.fromTo("#s5-pub", {opacity:0, scale:0.6}, {opacity:1, scale:1, duration:0.35, ease:"back.out(2.5)", immediateRender:false}, 3.1);\n'
js += fade_in("#s5-cap", 3.8, 20, 0.4)
js += '    tl.to("#root > *", {opacity:0, duration:0.3}, 6.35);\n'
files["publish"] = scene("publish", 6.7, css, body, js)

# ---------- 7. outro ----------
css = f"""
#o-l1 {{ position:absolute; left:0; right:0; top:390px; text-align:center; font-size:80px; font-weight:900; letter-spacing:-.02em; }}
#o-l2 {{ position:absolute; left:0; right:0; top:520px; text-align:center; font-size:80px; font-weight:900; letter-spacing:-.02em; color:{GOLD}; }}
#o-rule {{ position:absolute; left:810px; top:680px; width:300px; height:4px; background:{TEAL}; border-radius:2px; }}
"""
body = """    <div id="o-l1">Copilot writes the first draft.</div>
    <div id="o-l2">You make it right.</div>
    <div id="o-rule"></div>"""
js = fade_in("#o-l1", 0.1, 30, 0.6)
js += fade_in("#o-l2", 2.35, 30, 0.6)
js += '    tl.fromTo("#o-rule", {scaleX:0}, {scaleX:1, duration:0.6, ease:"power3.out"}, 2.9);\n'
files["outro"] = scene("outro", 5.6, css, body, js)

for sid, t in files.items():
    with open(os.path.join(OUT, "compositions", f"{sid}.html"), "w") as f:
        f.write(t)

hosts = "\n".join(
    f'      <div id="{sid}" data-composition-id="{sid}" data-composition-src="compositions/{sid}.html" '
    f'data-start="{s}" data-duration="{d}" data-track-index="1" data-track-kind="graphics" '
    f'data-width="1920" data-height="1080"></div>'
    for sid, s, d in SCENES)

index = f"""<!doctype html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1920, height=1080" />
    <script src="assets/gsap.min.js"></script>
    <style>
      * {{ margin:0; padding:0; box-sizing:border-box; }}
      html, body {{ margin:0; width:1920px; height:1080px; overflow:hidden; background:{NAVY}; }}
      #bg {{ position:absolute; inset:0; background:{NAVY}; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL}" data-width="1920" data-height="1080">
      <div id="bg"></div>
{hosts}
      <audio id="vo" class="clip" src="assets/voiceover.mp3" data-start="0" data-duration="55.07" data-track-index="2" data-volume="1"></audio>
    </div>
    <script>
      window.__timelines["main"] = gsap.timeline({{ paused: true }});
    </script>
  </body>
</html>
"""
with open(os.path.join(OUT, "index.html"), "w") as f:
    f.write(index)
print("ok", list(files))
