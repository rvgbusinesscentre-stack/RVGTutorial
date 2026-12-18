"""NAJAA NEW — komposisi gaya LUXE (high-end). Satu take, footage penuh 0–TOTAL.
python3 build.py  ->  index.html + scenes.json
"""
import json, html

TOTAL = 53.87
GOLD = "#D8B475"; GOLD2 = "#F3DDB0"; RED = "#A50034"

# ---------- Perkataan (betulkan ejaan ikut pengesahan pengguna) ----------
raw = json.load(open("timing_words_raw.json"))
words = []
for w in raw:
    t = w["w"]
    if t.startswith("-") and words:          # sambung token bersempang: knock-knock, side-by-side, ke-2
        words[-1]["w"] += t; words[-1]["e"] = w["e"]; continue
    if t == "%" and words:
        words[-1]["w"] += "%"; words[-1]["e"] = w["e"]; continue
    words.append(dict(w=t, s=w["s"], e=w["e"]))
FIX = {"kau-kau": "kaw-kaw", "bag": "beg", "French": "French", "Ada": "Ada"}
for w in words:
    w["w"] = FIX.get(w["w"], w["w"])
json.dump(words, open("timing_words.json", "w"), ensure_ascii=False, indent=1)

def at(word, after=0.0):
    """masa mula perkataan pertama (selepas `after`) yang sepadan."""
    for w in words:
        if w["s"] >= after - 1e-6 and w["w"].lower().rstrip(",.?!") == word.lower(): return w["s"]
    raise KeyError(word)

HL = {"kaw-kaw", "88%", "rm19", "rm16", "rm13", "rm10", "rm106", "rm14", "664", "knock-knock", "french", "door-in-door",
      "5", "10", "percuma", "beg", "biru", "pm", "najaa"}

els, tl, marks = [], [], []
def add(x): els.append(x)
def T(x): tl.append(x)
def sfx(id_, f, t, vol, d=0.8):
    add(f'<audio class="clip" id="{id_}" src="assets/{f}" data-start="{max(t,0):.3f}" data-duration="{d}" data-volume="{vol}" data-track-index="7"></audio>')

# ---------- Bahagian (segmen) ----------
B = dict(hook=0.0, intro=10.26, m1=at("Kita", 11.6), m2=at("Kita", 14.5), m3=at("Dan", 18.0), m4=at("Kita", 23.8),
         m5=at("Dan", 28.9), ben=at("Kontrak", 39.0), cta=at("So"), end=52.05)
ORDER = ["hook", "intro", "m1", "m2", "m3", "m4", "m5", "ben", "cta", "end"]
NAMES = dict(hook="Hook: promo kaw-kaw 88%", intro="Model apa je yang ada?", m1="01 Knock-Knock RM19", m2="02 Side-by-Side Door-in-Door RM16",
             m3="03 Side-by-Side 664 L RM13", m4="04 Top Freezer RM10", m5="05 French Door RM106", ben="Manfaat kontrak",
             cta="CTA beg biru / PM Najaa", end="Endcard")
for i, k in enumerate(ORDER):
    s = B[k]; e = B[ORDER[i + 1]] if i + 1 < len(ORDER) else TOTAL
    marks.append(dict(id=k, name=NAMES[k], start=round(s, 3), dur=round(e - s, 3)))

# ---------- Video + gerak kamera (punch-in halus ganti potongan) ----------
add(f'<video class="clip shot" id="v" src="assets/nn.mp4" muted playsinline data-start="0" data-duration="{TOTAL:.3f}" data-media-start="0" data-track-index="0"></video>')
add(f'<audio class="clip" id="vo" src="assets/vo.wav" data-start="0" data-duration="{TOTAL:.3f}" data-media-start="0" data-volume="1" data-track-index="5"></audio>')
T('tl.fromTo("#v",{opacity:0},{opacity:1,duration:.5},0);')
punch = ["intro", "m1", "m2", "m3", "m4", "m5", "ben", "cta"]
pts = [0.0] + [B[k] for k in punch] + [TOTAL]
for i in range(len(pts) - 1):
    a, b = pts[i], pts[i + 1]
    ox = [50, 46, 54, 50, 47, 53, 50, 50, 50][i]
    if i == 0:
        T(f'tl.fromTo("#v",{{scale:1.03,transformOrigin:"{ox}% 42%"}},{{scale:1.08,duration:{b-a:.3f},ease:"none"}},{a:.3f});'); continue
    T(f'tl.fromTo("#v",{{scale:1.15,transformOrigin:"{ox}% 42%"}},{{scale:1.06,duration:.75,ease:"power3.out",immediateRender:false}},{a:.3f});')
    T(f'tl.to("#v",{{scale:1.09,duration:{b-a-0.75:.3f},ease:"none"}},{a+0.75:.3f});')
    sid = f"sw{i}"
    add(f'<div class="clip sweep" id="{sid}" data-start="{a-0.05:.3f}" data-duration="0.8" data-track-index="6"></div>')
    T(f'tl.fromTo("#{sid}",{{x:-1400}},{{x:1400,duration:.7,ease:"power2.inOut"}},{a-0.05:.3f});')
    sfx(f"sx{i}", "swish.wav", a - 0.18, 0.09, 0.7)

# ---------- Sari kata (fade-up perkataan, kata kunci emas) ----------
def chunks(ws, maxw=4):
    out, cur = [], []
    KEEP = {"LG", "RM14", "RM19", "RM16", "RM13", "RM10", "RM106", "PM", "Najaa", "French"}
    for w in ws:
        if cur and w["w"][:1].isupper() and w["w"] not in KEEP: out.append(cur); cur = []
        cur.append(w)
        if len(cur) >= maxw or w["w"][-1:] in ",.?!": out.append(cur); cur = []
    if cur: out.append(cur)
    return out
G = chunks(words)
for gi, g in enumerate(G):
    a = g[0]["s"]; b = min(g[-1]["e"] + 0.3, G[gi + 1][0]["s"] if gi + 1 < len(G) else B["end"])
    if a >= B["end"]: continue
    b = min(b, B["end"])
    cid = f"c{gi}"
    spans = []
    for j, w in enumerate(g):
        t = w["w"].rstrip(",.")
        hl = " hl" if t.lower().rstrip("?!") in HL else ""
        spans.append(f'<span class="w{hl}" id="{cid}w{j}">{html.escape(t)}</span>')
    add(f'<div class="clip cap" id="{cid}" data-start="{a:.3f}" data-duration="{max(b-a,.12):.3f}" data-track-index="2">{" ".join(spans)}</div>')
    for j, w in enumerate(g):
        T(f'tl.fromTo("#{cid}w{j}",{{opacity:0,y:18}},{{opacity:1,y:0,duration:.22,ease:"power2.out"}},{w["s"]:.3f});')

# ---------- Grafik ----------
def out(sel, b): T(f'tl.to("{sel}",{{opacity:0,y:-12,duration:.3,ease:"power2.in"}},{b-0.3:.3f});')

# HOOK: kicker + "Promo kaw-kaw" + 88% count-up + cip tempoh
a, b = 0.9, B["intro"]
add(f'<div class="clip hook" id="hk" data-start="{a:.3f}" data-duration="{b-a:.3f}" data-track-index="3">'
    f'<div class="kick"><span class="pill">LG SUBSCRIBE · PETI AIS</span></div>'
    f'<div class="ser"><em>Promo</em> <b>KAW-KAW</b></div>'
    f'<div class="slabw"><div class="big"><b id="n88">0</b><sup>%</sup><span class="off">OFF</span><div class="shine"></div></div></div>'
    f'<div class="chips"><i id="ch0">8 bulan</i><i id="ch1">6 bulan</i><i id="ch2">RM14 sampai habis kontrak</i></div></div>')
T(f'tl.fromTo("#hk .kick",{{opacity:0,y:-16}},{{opacity:1,y:0,duration:.9,ease:"power3.out"}},{a:.3f});')
T(f'tl.fromTo("#hk .ser",{{opacity:0,y:30}},{{opacity:1,y:0,duration:.6,ease:"power3.out"}},{at("promo"):.3f});')
t88 = at("88%")
T(f'tl.fromTo("#hk .big",{{opacity:0,scale:.6,rotation:-12}},{{opacity:1,scale:1,rotation:-3,duration:.6,ease:"back.out(2)"}},{t88-0.25:.3f});')
T(f'const o88={{v:0}}; tl.to(o88,{{v:88,duration:1.0,ease:"power2.out",onUpdate:()=>{{document.getElementById("n88").textContent=Math.round(o88.v)}}}},{t88-0.2:.3f});')
T(f'tl.fromTo("#hk .big .shine",{{x:-400}},{{x:900,duration:1.0,ease:"power2.inOut"}},{t88+0.9:.3f});')
sfx("p88", "pop.wav", t88 + 0.75, 0.16)
for j, (wd, aft) in enumerate([("8", 6.5), ("6", 7.5), ("RM14", 8.0)]):
    tt = at(wd, aft)
    T(f'tl.fromTo("#ch{j}",{{opacity:0,y:20}},{{opacity:1,y:0,duration:.4,ease:"power3.out"}},{tt:.3f});')
out("#hk", b)

# INTRO: "5 model" pembahagi
a, b = B["intro"], B["m1"] + 0.25
add(f'<div class="clip intro" id="it" data-start="{a:.3f}" data-duration="{b-a:.3f}" data-track-index="3">'
    f'<div class="ser"><em>Ada</em> <b>5 MODEL</b> <em>pilihan</em></div><div class="ln"></div></div>')
T(f'tl.fromTo("#it .ln",{{scaleX:0}},{{scaleX:1,duration:.7,ease:"power3.inOut"}},{a:.3f});')
T(f'tl.fromTo("#it .ser",{{opacity:0,y:20}},{{opacity:1,y:0,duration:.6,ease:"power3.out"}},{a+0.2:.3f});')
out("#it", b)

# KAD MODEL
MODELS = [
    ("m1", "01", "Peti ais", "Knock-Knock", "serendah", "RM19", 19, at("RM19"), None),
    ("m2", "02", "Side-by-Side", "Door-in-Door", "serendah", "RM16", 16, at("RM16"), None),
    ("m3", "03", "Side-by-Side", "664 Liter", "serendah", "RM13", 13, at("RM13"), None),
    ("m4", "04", "Model", "Top Freezer", "serendah", "RM10", 10, at("RM10"), None),
    ("m5", "05", "4 Pintu", "French Door", "hanya", "RM106", 106, at("RM106"), ("RM14 sampai habis kontrak", at("RM14", 34))),
]
for k, num, pre, name, lbl, price, val, tp, chip in MODELS:
    a = B[k] + 0.15; b = B[ORDER[ORDER.index(k) + 1]]
    chip_html = f'<div class="mchip">{html.escape(chip[0])}</div>' if chip else ""
    add(f'<div class="clip mcard" id="{k}c" data-start="{a:.3f}" data-duration="{b-a:.3f}" data-track-index="3">'
        f'<div class="idx"><b>{num}</b><span>/ 05</span><i></i><em>PETI AIS</em></div>'
        f'<div class="pre">{html.escape(pre)}</div><div class="nm">{html.escape(name)}</div>'
        f'<div class="pr"><span class="lb">{lbl}</span><span class="rm">RM</span><span class="val" id="{k}v">0</span></div>{chip_html}'
        f'<div class="shine"></div></div>')
    T(f'tl.fromTo("#{k}c",{{clipPath:"inset(0% 100% 0% 0%)"}},{{clipPath:"inset(0% 0% 0% 0%)",duration:.7,ease:"power3.inOut"}},{a:.3f});')
    T(f'tl.fromTo("#{k}c .idx i",{{scaleX:0}},{{scaleX:1,duration:.8,ease:"power3.out"}},{a+0.3:.3f});')
    T(f'tl.fromTo("#{k}c .pre, #{k}c .nm",{{opacity:0,y:24}},{{opacity:1,y:0,duration:.55,stagger:.1,ease:"power3.out"}},{a+0.25:.3f});')
    T(f'tl.fromTo("#{k}c .pr",{{opacity:0,y:16}},{{opacity:1,y:0,duration:.45,ease:"power3.out"}},{tp-0.3:.3f});')
    T(f'const o{k}={{v:0}}; tl.to(o{k},{{v:{val},duration:.8,ease:"power2.out",onUpdate:()=>{{document.getElementById("{k}v").textContent=Math.round(o{k}.v)}}}},{tp-0.25:.3f});')
    T(f'tl.fromTo("#{k}c .shine",{{x:-700}},{{x:900,duration:.9,ease:"power2.inOut"}},{tp+0.55:.3f});')
    sfx(f"{k}p", "pop.wav", tp + 0.5, 0.14)
    if chip: T(f'tl.fromTo("#{k}c .mchip",{{opacity:0,y:14}},{{opacity:1,y:0,duration:.4,ease:"power3.out"}},{chip[1]:.3f});')
    out(f"#{k}c", b)

# MANFAAT
a, b = B["ben"] + 0.1, B["cta"]
ROWS = [("Kontrak 5 tahun", at("Kontrak", 39)), ("General warranty sepanjang kontrak", at("general")),
        ("Warranty compressor & motor 10 tahun", at("Warranty", 42.3)), ("Servis percuma tahun ke-2 & ke-4", at("percuma"))]
add(f'<div class="clip ben" id="bn" data-start="{a:.3f}" data-duration="{b-a:.3f}" data-track-index="3">'
    f'<div class="kick"><span>TERMASUK</span></div>'
    + "".join(f'<div class="row" id="br{j}"><i>✓</i><span>{html.escape(t)}</span></div>' for j, (t, _) in enumerate(ROWS)) + '</div>')
T(f'tl.fromTo("#bn",{{clipPath:"inset(0% 100% 0% 0%)"}},{{clipPath:"inset(0% 0% 0% 0%)",duration:.7,ease:"power3.inOut"}},{a:.3f});')
for j, (_, rt) in enumerate(ROWS):
    rt = max(rt, a + 0.3)
    T(f'tl.fromTo("#br{j}",{{opacity:0,x:-24}},{{opacity:1,x:0,duration:.45,ease:"power3.out"}},{rt:.3f});')
    T(f'tl.fromTo("#br{j} i",{{scale:0}},{{scale:1,duration:.35,ease:"back.out(2.5)"}},{rt+0.1:.3f});')
    if j: sfx(f"bk{j}", "pop.wav", rt + 0.1, 0.12)
out("#bn", b)

# CTA (teks sahaja — tiada butang palsu)
a = B["cta"] + 0.1; b1 = at("tekan"); b2 = at("Ataupun"); e = B["end"]
add(f'<div class="clip cta" id="ct0" data-start="{a:.3f}" data-duration="{b1-a:.3f}" data-track-index="3"><div class="ser"><em>Macam mana</em></div><div class="ser2">nak dapatkan?</div></div>')
T(f'tl.fromTo("#ct0 > *",{{opacity:0,y:24}},{{opacity:1,y:0,duration:.55,stagger:.12,ease:"power3.out"}},{a:.3f});')
out("#ct0", b1)
add(f'<div class="clip cta" id="ct1" data-start="{b1:.3f}" data-duration="{b2-b1:.3f}" data-track-index="3"><div class="kick2">Tekan</div><div class="ser2">beg <span class="blue">biru</span> 👇</div></div>')
T(f'tl.fromTo("#ct1 > *",{{opacity:0,y:24}},{{opacity:1,y:0,duration:.45,stagger:.1,ease:"power3.out"}},{b1:.3f});')
out("#ct1", b2)
add(f'<div class="clip cta" id="ct2" data-start="{b2:.3f}" data-duration="{e-b2:.3f}" data-track-index="3"><div class="kick2">Ataupun terus</div><div class="ser2">PM <em>Najaa</em> 💬</div></div>')
T(f'tl.fromTo("#ct2 > *",{{opacity:0,y:24}},{{opacity:1,y:0,duration:.45,stagger:.1,ease:"power3.out"}},{b2:.3f});')
sfx("ctp", "pop.wav", b2, 0.14)

# ENDCARD
s0 = B["end"]; d = TOTAL - s0
add(f'<div class="clip endcard" id="ec" data-start="{s0:.3f}" data-duration="{d:.3f}" data-track-index="4">'
    f'<img src="assets/lg_subscribe_badge.png" alt="LG Subscribe"><div class="pm">PM</div><div class="nm">Najaa</div>'
    f'<div class="bar"></div><div class="ln">Promo peti ais <b>88% OFF</b></div></div>')
T(f'tl.fromTo("#ec",{{opacity:0}},{{opacity:1,duration:.4}},{s0:.3f});')
T(f'tl.fromTo("#ec > *",{{y:26,opacity:0}},{{y:0,opacity:1,duration:.6,stagger:.09,ease:"power3.out"}},{s0+0.2:.3f});')
T(f'tl.fromTo("#ec .bar",{{scaleX:0}},{{scaleX:1,duration:.7,ease:"power3.inOut"}},{s0+0.5:.3f});')
T(f'tl.to("#logo",{{opacity:0,duration:.3}},{s0:.3f});')

add(f'<div class="clip grade" id="grade" data-start="0" data-duration="{TOTAL:.3f}" data-track-index="1"></div>')
add(f'<div class="clip logo" id="logo" data-start="0" data-duration="{TOTAL:.3f}" data-track-index="8"><img src="assets/lg_subscribe_badge.png" alt="LG Subscribe"></div>')
T('tl.fromTo("#logo img",{opacity:0,y:-10},{opacity:1,y:0,duration:.6,ease:"power2.out"},0.2);')

json.dump(marks, open("scenes.json", "w"), indent=1, ensure_ascii=False)
vids = [x for x in els if x.startswith("<video")]; rest = [x for x in els if not x.startswith("<video")]
CSS = f"""
  @font-face {{ font-family:"NJ Sans"; src:url("assets/fonts/InterDisplay-Light.otf"); font-weight:300; }}
  @font-face {{ font-family:"NJ Sans"; src:url("assets/fonts/InterDisplay-Bold.otf"); font-weight:700; }}
  @font-face {{ font-family:"NJ Sans"; src:url("assets/fonts/InterDisplay-ExtraBold.otf"); font-weight:800; }}
  @font-face {{ font-family:"NJ Sans"; src:url("assets/fonts/InterDisplay-Black.otf"); font-weight:900; }}
  @font-face {{ font-family:"NJ Serif"; src:url("assets/fonts/playfair-display-latin-600-normal.woff2"); font-weight:600; }}
  @font-face {{ font-family:"NJ Serif"; src:url("assets/fonts/playfair-display-latin-600-italic.woff2"); font-weight:600; font-style:italic; }}
  @font-face {{ font-family:"NJ Serif"; src:url("assets/fonts/playfair-display-latin-800-normal.woff2"); font-weight:800; }}
  @font-face {{ font-family:"NJ Serif"; src:url("assets/fonts/playfair-display-latin-800-italic.woff2"); font-weight:800; font-style:italic; }}
  @font-face {{ font-family:"NJ Emoji"; src:url("assets/fonts/NotoColorEmoji.ttf"); }}
  :root {{ --gold:{GOLD}; --gold2:{GOLD2}; --red:{RED}; --glass:rgba(12,12,14,.58); --lg:#E4002B; --lg2:#FF4D6A; --yel:#FFD24D; }}
  html,body {{ margin:0; background:#0a0a0b; }}
  #root {{ position:relative; width:1080px; height:1920px; overflow:hidden; background:#0a0a0b; font-family:"NJ Sans","NJ Emoji",sans-serif; color:#fff; }}
  #stage {{ position:absolute; inset:0; }}
  .clip {{ position:absolute; }}
  em {{ font-style:italic; }}
  .shot {{ left:0; top:0; width:1080px; height:1920px; object-fit:cover; filter:contrast(1.05) saturate(1.16) brightness(1.1); }}
  .grade {{ inset:0; z-index:50; pointer-events:none;
           background:radial-gradient(ellipse 85% 60% at 50% 45%,rgba(0,0,0,0) 60%,rgba(0,0,0,.18) 100%),
                      linear-gradient(180deg,rgba(0,0,0,.38) 0%,rgba(0,0,0,0) 26%,rgba(0,0,0,0) 66%,rgba(0,0,0,.45) 100%); }}
  .sweep {{ left:0; top:0; width:900px; height:1920px; z-index:60; pointer-events:none; mix-blend-mode:screen;
           background:linear-gradient(100deg,rgba(0,0,0,0) 30%,rgba(243,221,176,.28) 48%,rgba(255,255,255,.4) 50%,rgba(243,221,176,.28) 52%,rgba(0,0,0,0) 70%); }}
  .logo {{ left:0; right:0; top:150px; z-index:80; display:flex; justify-content:center; }}
  .logo img {{ height:50px; }}
  .cap {{ left:70px; right:70px; top:1430px; z-index:70; text-align:center; font-weight:900; font-size:64px; line-height:1.3; letter-spacing:-.5px;
         text-shadow:0 3px 18px rgba(0,0,0,.75),0 0 3px rgba(0,0,0,.6); }}
  .cap .w {{ display:inline-block; }}
  .cap .hl {{ background:var(--lg); color:#fff; padding:0 16px 4px; border-radius:12px; text-shadow:none; box-shadow:0 6px 18px rgba(228,0,43,.35); }}
  .kick {{ display:flex; justify-content:center; }}
  .pill {{ display:inline-block; background:var(--lg); color:#fff; font-weight:800; font-size:30px; letter-spacing:5px; padding:12px 26px 10px; border-radius:999px; box-shadow:0 8px 22px rgba(0,0,0,.3); }}
  .ser {{ font-family:"NJ Serif",serif; font-weight:600; }}
  .ser b {{ font-family:"NJ Sans",sans-serif; font-weight:900; letter-spacing:-1px; font-style:normal; }}
  .hook {{ left:0; right:0; top:255px; z-index:72; text-align:center; }}
  .hook .ser {{ font-size:96px; line-height:1; margin-top:26px; text-shadow:0 4px 26px rgba(0,0,0,.65); }}
  .hook .ser b {{ color:var(--yel); font-size:100px; }}
  .slabw {{ display:flex; justify-content:center; margin-top:26px; }}
  .hook .big {{ position:relative; overflow:hidden; display:flex; align-items:center; background:#fff; padding:6px 40px 2px; border-radius:22px;
               box-shadow:0 18px 40px rgba(0,0,0,.35), 0 0 0 6px var(--lg); transform:rotate(-3deg); }}
  .hook .big b, .hook .big sup, .hook .big .off {{ color:var(--lg); font-style:normal; }}
  .hook .big b {{ font-family:"NJ Serif",serif; font-weight:800; font-size:210px; line-height:1.05; letter-spacing:-6px; }}
  .hook .big sup {{ font-family:"NJ Serif",serif; font-weight:800; font-size:90px; line-height:1; align-self:flex-start; margin:30px 8px 0 4px; }}
  .hook .big .off {{ font-family:"NJ Sans",sans-serif; font-weight:900; font-size:120px; line-height:1; letter-spacing:-3px; margin-left:18px; color:#111; }}
  .shine {{ position:absolute; top:0; left:0; width:200px; height:100%; transform:skewX(-20deg); pointer-events:none;
           background:linear-gradient(90deg,rgba(255,255,255,0),rgba(255,255,255,.75),rgba(255,255,255,0)); }}
  .chips {{ display:flex; justify-content:center; flex-wrap:wrap; gap:14px; margin:34px 70px 0; }}
  .chips i, .mchip {{ font-style:normal; font-weight:800; font-size:34px; padding:12px 26px; border-radius:999px; background:#fff; color:#111; box-shadow:0 8px 20px rgba(0,0,0,.3); }}
  .chips i:last-child {{ background:var(--lg); color:#fff; }}
  .intro {{ left:0; right:0; top:320px; z-index:72; display:flex; flex-direction:column; align-items:center; gap:22px; }}
  .intro .ln {{ width:180px; height:8px; border-radius:4px; background:var(--lg); }}
  .intro .ser {{ font-size:66px; text-shadow:0 4px 26px rgba(0,0,0,.65); }}
  .intro .ser b {{ display:inline-block; background:var(--lg); color:#fff; font-size:72px; padding:2px 20px 8px; border-radius:14px; text-shadow:none; margin:0 8px; }}
  .mcard {{ left:60px; top:250px; width:660px; z-index:72; box-sizing:border-box; overflow:hidden; border-radius:20px;
           background:rgba(14,14,16,.72); backdrop-filter:blur(24px); -webkit-backdrop-filter:blur(24px); box-shadow:0 26px 60px rgba(0,0,0,.4); }}
  .mcard .idx {{ display:flex; align-items:center; gap:12px; background:var(--lg); color:#fff; font-weight:800; font-size:28px; letter-spacing:3px; padding:16px 36px; }}
  .mcard .idx b {{ font-family:"NJ Sans",sans-serif; font-size:40px; font-weight:900; letter-spacing:0; }}
  .mcard .idx span {{ opacity:.8; }}
  .mcard .idx i {{ flex:1; height:3px; background:rgba(255,255,255,.55); transform-origin:0 50%; margin:0 8px; }}
  .mcard .idx em {{ font-style:normal; font-size:24px; letter-spacing:5px; }}
  .mcard .pre {{ margin:24px 36px 0; font-weight:800; font-size:30px; letter-spacing:4px; text-transform:uppercase; color:var(--gold2); }}
  .mcard .nm {{ margin:4px 36px 0; font-family:"NJ Serif",serif; font-weight:800; font-size:74px; line-height:1.02; letter-spacing:-1px; color:#fff; }}
  .mcard .pr {{ display:flex; align-items:center; gap:18px; margin:22px 36px 32px; }}
  .mcard .lb {{ font-weight:800; font-size:28px; letter-spacing:3px; text-transform:uppercase; color:rgba(255,255,255,.85); }}
  .mcard .rm, .mcard .val {{ font-family:"NJ Sans",sans-serif; font-weight:900; color:#fff; }}
  .mcard .rm {{ font-size:56px; background:var(--lg); padding:14px 6px 14px 22px; border-radius:16px 0 0 16px; margin-right:-18px; line-height:1; }}
  .mcard .val {{ font-size:104px; line-height:.82; letter-spacing:-3px; background:var(--lg); padding:12px 22px 6px 6px; border-radius:0 16px 16px 0; }}
  .mcard .mchip {{ display:inline-block; margin:-14px 36px 30px; font-size:28px; }}
  .ben {{ left:60px; right:60px; top:270px; z-index:72; padding:0 0 34px; display:flex; flex-direction:column; gap:22px; overflow:hidden;
         background:rgba(14,14,16,.72); backdrop-filter:blur(24px); -webkit-backdrop-filter:blur(24px); border-radius:20px; box-shadow:0 26px 60px rgba(0,0,0,.4); }}
  .ben .kick {{ justify-content:flex-start; background:var(--lg); padding:16px 40px; margin-bottom:8px; }}
  .ben .kick span {{ color:#fff; font-weight:900; font-size:30px; letter-spacing:6px; }}
  .ben .row {{ display:flex; align-items:center; gap:22px; padding:0 40px; font-weight:800; font-size:40px; letter-spacing:-.3px; }}
  .ben .row i {{ font-style:normal; flex:none; width:54px; height:54px; border-radius:50%; background:var(--lg); color:#fff;
                display:flex; align-items:center; justify-content:center; font-size:32px; font-family:"NJ Sans",sans-serif; font-weight:900; }}
  .cta {{ left:70px; right:70px; top:260px; z-index:72; text-align:center; padding:36px 20px 42px; border-radius:20px;
         background:rgba(14,14,16,.72); backdrop-filter:blur(24px); -webkit-backdrop-filter:blur(24px); box-shadow:0 26px 60px rgba(0,0,0,.4); }}
  .cta .ser {{ font-size:84px; color:var(--yel); }}
  .cta .ser2 {{ font-family:"NJ Sans","NJ Emoji",sans-serif; font-weight:900; font-size:108px; line-height:1.05; letter-spacing:-2px; }}
  .cta .ser2 em {{ font-style:normal; color:var(--lg2); }}
  .cta .ser2 .blue {{ color:#3D8BFF; }}
  .cta .kick2 {{ display:inline-block; font-weight:900; font-size:32px; letter-spacing:6px; text-transform:uppercase; color:#fff; background:var(--lg); padding:10px 22px 8px; border-radius:999px; margin-bottom:16px; }}
  .endcard {{ inset:0; z-index:78; background:rgba(8,8,9,.75); backdrop-filter:blur(30px); -webkit-backdrop-filter:blur(30px);
             display:flex; flex-direction:column; align-items:center; justify-content:center; padding-bottom:120px; }}
  .endcard img {{ height:64px; margin-bottom:70px; }}
  .endcard .pm {{ font-weight:900; font-size:40px; letter-spacing:12px; padding:10px 20px 8px 32px; border-radius:999px; background:var(--lg); color:#fff; }}
  .endcard .nm {{ font-family:"NJ Serif",serif; font-style:italic; font-weight:800; font-size:220px; line-height:1.1; letter-spacing:-4px; }}
  .endcard .bar {{ width:140px; height:8px; border-radius:4px; background:var(--lg); margin:20px 0 30px; }}
  .endcard .ln {{ font-weight:800; font-size:42px; color:#fff; }}
  .endcard .ln b {{ color:var(--yel); }}
"""
page = f"""<!doctype html>
<html><head><meta charset="utf-8"><style>{CSS}</style></head>
<body>
<div id="root" data-composition-id="root" data-width="1080" data-height="1920" data-duration="{TOTAL:.3f}">
<div id="stage">
{chr(10).join(vids)}
</div>
{chr(10).join(rest)}
</div>
<script src="assets/gsap.min.js"></script>
<script>
  const tl = gsap.timeline({{ paused: true }});
{chr(10).join("  " + x for x in tl)}
  window.__timelines = window.__timelines || {{}};
  window.__timelines["root"] = tl;
</script>
</body></html>
"""
open("index.html", "w").write(page)
print(f"index.html (LUXE): {len(words)} perkataan, {len(els)} elemen, durasi {TOTAL:.2f} s")
for m in marks: print(f"  {m['start']:6.2f} +{m['dur']:5.2f}  {m['name']}")
