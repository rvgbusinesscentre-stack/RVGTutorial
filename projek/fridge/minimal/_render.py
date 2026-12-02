
# ================= Bahagian visual: MODERN MINIMAL (peti ais) =================
INK, RED, GREY = "#111111", "#A50034", "#8A8A8A"
GLASS = "background:rgba(18,18,22,.38); backdrop-filter:blur(22px) saturate(1.2); -webkit-backdrop-filter:blur(22px) saturate(1.2); border:1.5px solid rgba(255,255,255,.22);"
T1 = {"PETI AIS": "Peti ais baru?", "MACAM-MACAM": "Macam-macam", "TAK PERLU BAYAR": "Tak perlu bayar", "ANSURAN": "Ansuran", "PM NAJAA": "PM Najaa"}
T2 = {"PETI AIS": "", "MACAM-MACAM": "MODEL", "TAK PERLU BAYAR": "SEKALIGUS", "ANSURAN": "BULANAN", "PM NAJAA": "SEKARANG"}
CATS = {"2 PINTU": ("01", "2 Pintu"), "SIDE BY SIDE": ("02", "Side by Side"), "FRENCH DOOR": ("03", "French Door"), "DESIGN PREMIUM": ("04", "Design Premium")}

scene_starts = {sc["s0"] for sc in SCENES[1:]}
for i, sh in enumerate(shots):
    last = i == len(shots) - 1
    d = sh["d"] + (0 if last else TAIL)
    vid = f'v{i:02d}'
    els.append(f'<video class="clip shot" id="{vid}" src="assets/{sh["f"]}.mp4" muted playsinline style="z-index:{i+1}" '
               f'data-start="{sh["st"]:.3f}" data-duration="{d:.3f}" data-media-start="{sh["ms"]:.3f}" data-track-index="0"></video>')
    tl.append(f'tl.fromTo("#{vid}",{{scale:1.02}},{{scale:1.07,duration:{d:.3f},ease:"none"}},{sh["st"]:.3f});')
    if i == 0:
        tl.append(f'tl.fromTo("#{vid}",{{opacity:0}},{{opacity:1,duration:.6}},0);'); continue
    c = sh["st"]; prev = shots[i - 1]
    if prev["f"] == sh["f"] and abs(sh["ms"] - (prev["ms"] + prev["d"])) < 0.05:
        cuts.append((c, "seamless")); continue
    if any(abs(c - s) < 0.02 for s in scene_starts):
        lid = f"ln{i:02d}"
        els.append(f'<div class="clip wline" id="{lid}" data-start="{c:.3f}" data-duration="0.55" data-track-index="6"></div>')
        tl.append(f'tl.fromTo("#{vid}",{{clipPath:"inset(0% 0% 0% 100%)"}},{{clipPath:"inset(0% 0% 0% 0%)",duration:.5,ease:"power3.inOut"}},{c:.3f});')
        tl.append(f'tl.fromTo("#{lid}",{{x:1080}},{{x:-8,duration:.5,ease:"power3.inOut"}},{c:.3f});')
        cuts.append((c, "wipe"))
    else:
        tl.append(f'tl.fromTo("#{vid}",{{opacity:0}},{{opacity:1,duration:.15,ease:"none"}},{c:.3f});')
        cuts.append((c, "cut"))

for au in audios:
    els.append(f'<audio class="clip" id="{au["id"]}" src="assets/{au["f"]}" data-start="{au["st"]:.3f}" data-duration="{au["d"]:.3f}" '
               f'data-media-start="{au["ms"]:.3f}" data-volume="1" data-track-index="5"></audio>')

def chunks(words, maxw=3):
    out, cur = [], []
    for w in words:
        cur.append(w)
        if len(cur) >= maxw or w["txt"][-1:] in ",.?!": out.append(cur); cur = []
    if cur: out.append(cur)
    return out

for sc in SCENES:
    s0, dur, A = sc["s0"], sc["dur"], sc["anchor"]; end = s0 + dur
    groups = chunks(sc["words"])
    for gi, g in enumerate(groups):
        cid = f'{sc["id"]}c{gi}'
        a = g[0]["rs"]; b = min(g[-1]["re"] + 0.18, end)
        if gi + 1 < len(groups): b = min(b, groups[gi + 1][0]["rs"])
        spans = "".join(f'<span class="w" id="{cid}w{j}">{html.escape(w["txt"].rstrip(",."))}</span>' for j, w in enumerate(g))
        els.append(f'<div class="clip cap" id="{cid}" data-start="{a:.3f}" data-duration="{max(b-a,0.1):.3f}" data-track-index="2">{spans}</div>')
        tl.append(f'tl.fromTo("#{cid}",{{opacity:0,y:8}},{{opacity:1,y:0,duration:.2,ease:"power2.out"}},{a:.3f});')
        for j, w in enumerate(g):
            tl.append(f'tl.fromTo("#{cid}w{j}",{{backgroundSize:"0% 6px"}},{{backgroundSize:"100% 6px",duration:.18,ease:"power2.out"}},{w["rs"]:.3f});')
    if "title" in sc:
        an, (l1, l2) = sc["title"]; a = A(an); tid = sc["id"] + "t"
        en = s0 + dur
        els.append(f'<div class="clip title" id="{tid}" data-start="{a:.3f}" data-duration="{en-a:.3f}" data-track-index="3">'
                   f'<div class="bar"></div><div class="t1">{html.escape(T1.get(l1, l1.capitalize()))}</div>'
                   f'<div class="t2">{html.escape(T2.get(l1, l2))}</div></div>')
        tl.append(f'tl.from("#{tid}",{{clipPath:"inset(0% 100% 0% 0%)",duration:.6,ease:"power3.inOut"}},{a:.3f});')
        tl.append(f'tl.from("#{tid} .t1, #{tid} .t2",{{y:26,opacity:0,duration:.5,stagger:.1,ease:"power3.out"}},{a+0.25:.3f});')
        tl.append(f'tl.to("#{tid}",{{opacity:0,duration:.25}},{en-0.25:.3f});')
    if "sublogo" in sc:
        a = A(sc["sublogo"]); sid = sc["id"] + "s"
        b = A(sc["title"][0]) if "title" in sc else s0 + dur
        els.append(f'<div class="clip sublogo" id="{sid}" data-start="{a:.3f}" data-duration="{b-a:.3f}" data-track-index="3">'
                   f'<span>dengan</span><img src="assets/lg_subscribe_badge.png" alt="LG Subscribe"></div>')
        tl.append(f'tl.from("#{sid}",{{opacity:0,x:-14,duration:.45,ease:"power2.out"}},{a:.3f});')
        tl.append(f'tl.to("#{sid}",{{opacity:0,duration:.2}},{b-0.2:.3f});')
    if "chip" in sc:
        an, txt = sc["chip"]; a = A(an); cid = sc["id"] + "k"
        if txt in CATS:
            num, lbl = CATS[txt]
            els.append(f'<div class="clip badge" id="{cid}" data-start="{a:.3f}" data-duration="{s0+dur-a:.3f}" data-track-index="3">'
                       f'<div class="num"><span>{num}</span></div><div class="hair"></div><div class="lbl"><small>JENIS</small>{html.escape(lbl)}</div></div>')
            tl.append(f'tl.from("#{cid} .num span",{{yPercent:100,duration:.55,ease:"power3.out"}},{a:.3f});')
            tl.append(f'tl.from("#{cid} .hair",{{scaleY:0,duration:.45,ease:"power3.out"}},{a+0.15:.3f});')
            tl.append(f'tl.from("#{cid} .lbl",{{x:-20,opacity:0,duration:.45,ease:"power3.out"}},{a+0.25:.3f});')
        else:
            els.append(f'<div class="clip note" id="{cid}" data-start="{a:.3f}" data-duration="{s0+dur-a:.3f}" data-track-index="3"><i></i>{html.escape(txt)}</div>')
            tl.append(f'tl.from("#{cid}",{{opacity:0,x:-14,duration:.4,ease:"power2.out"}},{a:.3f});')
    if sc.get("endcard"):
        eid = sc["id"] + "e"
        els.append(f'<div class="clip endcard" id="{eid}" data-start="{s0:.3f}" data-duration="{dur:.3f}" data-track-index="4">'
                   f'<img src="assets/lg_subscribe_badge.png" alt="LG Subscribe"><div class="pm">PM</div><div class="nm">NAJAA</div>'
                   f'<div class="bar"></div><div class="ln">Survey ikut bajet rumah korang</div></div>')
        tl.append(f'tl.from("#{eid}",{{clipPath:"inset(0% 0% 0% 100%)",duration:.6,ease:"power3.inOut"}},{s0:.3f});')
        tl.append(f'tl.from("#{eid} > *",{{y:24,opacity:0,duration:.5,stagger:.08,ease:"power3.out"}},{s0+0.3:.3f});')
        tl.append(f'tl.to("#logo",{{opacity:0,duration:.2}},{s0:.3f});')

els.append(f'<div class="clip grade" id="grade" data-start="0" data-duration="{TOTAL:.3f}" data-track-index="1"></div>')
els.append(f'<div class="clip logo" id="logo" data-start="0" data-duration="{TOTAL:.3f}" data-track-index="8"><img src="assets/lg_subscribe_badge.png" alt="LG Subscribe"></div>')
tl.append('tl.from("#logo img",{opacity:0,y:-10,duration:.6,ease:"power2.out"},0.2);')

json.dump([dict(id=i, name=n, start=round(s, 3), dur=d) for i, n, s, d in marks], open("scenes.json", "w"), indent=1, ensure_ascii=False)
json.dump([dict(t=round(c, 3), type=x) for c, x in cuts], open("cuts.json", "w"), indent=1)
vids = [e for e in els if e.startswith("<video")]; rest = [e for e in els if not e.startswith("<video")]
page = f"""<!doctype html>
<html><head><meta charset="utf-8">
<style>
  @font-face {{ font-family:"NJ Min"; src:url("assets/fonts/InterDisplay-Light.otf"); font-weight:300; }}
  @font-face {{ font-family:"NJ Min"; src:url("assets/fonts/InterDisplay-Bold.otf"); font-weight:700; }}
  @font-face {{ font-family:"NJ Min"; src:url("assets/fonts/InterDisplay-ExtraBold.otf"); font-weight:800; }}
  @font-face {{ font-family:"NJ Min"; src:url("assets/fonts/InterDisplay-Black.otf"); font-weight:900; }}
  :root {{ --ink:{INK}; --red:{RED}; --grey:{GREY}; }}
  html,body {{ margin:0; background:#111; }}
  #root {{ position:relative; width:1080px; height:1920px; overflow:hidden; background:#111; font-family:"NJ Min",sans-serif; }}
  #stage {{ position:absolute; inset:0; }}
  .clip {{ position:absolute; }}
  .shot {{ left:0; top:0; width:1080px; height:1920px; object-fit:cover; transform-origin:50% 50%; filter:saturate(.92) contrast(1.04) brightness(1.03); }}
  .grade {{ inset:0; z-index:50; pointer-events:none; background:linear-gradient(180deg,rgba(0,0,0,.30) 0%,rgba(0,0,0,0) 20%,rgba(0,0,0,0) 62%,rgba(0,0,0,.45) 100%); }}
  .wline {{ left:0; top:0; width:8px; height:1920px; background:var(--red); z-index:60; }}
  .logo {{ left:0; right:0; top:180px; z-index:80; display:flex; justify-content:center; }}
  .logo img {{ height:52px; }}
  .cap {{ left:90px; right:150px; top:1330px; z-index:70; text-align:center; font-weight:800; font-size:60px; line-height:1.18; color:#fff;
          text-shadow:0 2px 18px rgba(0,0,0,.55); letter-spacing:-.5px; }}
  .cap .w {{ display:inline-block; margin:0 8px; padding-bottom:6px; background:linear-gradient(var(--red),var(--red)) no-repeat 0 100%/0% 6px; }}
  .title {{ left:70px; top:300px; z-index:70; {GLASS} padding:30px 44px 34px 58px; border-radius:6px; }}
  .title .bar {{ position:absolute; left:0; top:0; bottom:0; width:12px; background:var(--red); }}
  .title .t1 {{ font-weight:900; font-size:104px; line-height:1; color:#fff; letter-spacing:-3px; white-space:nowrap; }}
  .title .t2 {{ margin-top:12px; font-weight:700; font-size:34px; letter-spacing:8px; color:rgba(255,255,255,.75); }}
  .title .t2:empty {{ display:none; }}
  .badge {{ left:70px; top:290px; z-index:70; display:flex; align-items:center; gap:28px; color:#fff; }}
  .badge .num {{ overflow:hidden; font-weight:300; font-size:150px; line-height:1; letter-spacing:-6px; text-shadow:0 2px 20px rgba(0,0,0,.35); }}
  .badge .num span {{ display:block; }}
  .badge .hair {{ width:3px; height:120px; background:#fff; transform-origin:50% 0; }}
  .badge .lbl {{ font-weight:800; font-size:52px; text-shadow:0 2px 16px rgba(0,0,0,.4); }}
  .badge .lbl small {{ display:block; font-weight:700; font-size:24px; letter-spacing:8px; color:rgba(255,255,255,.75); margin-bottom:6px; }}
  .note {{ left:76px; top:300px; z-index:70; color:#fff; font-weight:700; font-size:34px; letter-spacing:5px; display:flex; align-items:center; gap:16px; padding:14px 26px;
          {GLASS} border-radius:6px; }}
  .note i {{ width:14px; height:14px; border-radius:50%; background:#ff4d7a; }}
  .sublogo {{ left:70px; top:300px; z-index:70; {GLASS} color:#fff; font-weight:700; font-size:38px; padding:14px 26px; border-radius:6px; display:flex; align-items:center; gap:16px; }}
  .sublogo img {{ height:40px; }}
  .endcard {{ inset:0; z-index:78; background:rgba(10,10,12,.55); backdrop-filter:blur(26px); -webkit-backdrop-filter:blur(26px); display:flex; flex-direction:column;
             align-items:center; justify-content:center; padding-bottom:120px; }}
  .endcard img {{ height:70px; margin-bottom:60px; }}
  .endcard .pm {{ font-weight:700; font-size:40px; letter-spacing:18px; color:rgba(255,255,255,.7); margin-left:18px; }}
  .endcard .nm {{ font-weight:900; font-size:210px; letter-spacing:-8px; color:#fff; line-height:1; }}
  .endcard .bar {{ width:90px; height:8px; background:var(--red); margin:30px 0 26px; }}
  .endcard .ln {{ font-weight:700; font-size:40px; color:rgba(255,255,255,.75); }}
</style></head>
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
print(f"index.html (peti ais minimal): {len(shots)} shot, {len(cuts)} potongan, durasi {TOTAL:.2f} s")
