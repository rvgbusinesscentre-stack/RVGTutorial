
# ================= Bahagian visual: MODERN MINIMAL =================
INK, RED, GREY = "#111111", "#A50034", "#8A8A8A"
els, tl, cuts = [], [], []
def sfx(id_, f, at, vol, d=0.6, track=7):
    els.append(f'<audio class="clip" id="{id_}" src="assets/{f}" data-start="{max(at,0):.3f}" data-duration="{d}" data-volume="{vol}" data-track-index="{track}"></audio>')

scene_starts = {sc["s0"] for sc in SCENES[1:]}
for i, sh in enumerate(shots):
    last = i == len(shots) - 1
    d = sh["d"] + (0 if last else TAIL)
    vid = f"v{i:02d}"
    els.append(f'<video class="clip shot" id="{vid}" src="assets/{sh["f"]}.mp4" muted playsinline style="z-index:{i+1}" '
               f'data-start="{sh["st"]:.3f}" data-duration="{d:.3f}" data-media-start="{sh["ms"]:.3f}" data-track-index="0"></video>')
    tl.append(f'tl.fromTo("#{vid}",{{scale:1.02}},{{scale:1.07,duration:{d:.3f},ease:"none"}},{sh["st"]:.3f});')   # dolly perlahan
    if i == 0:
        tl.append(f'tl.fromTo("#{vid}",{{opacity:0}},{{opacity:1,duration:.6}},0);'); continue
    c = sh["st"]; prev = shots[i - 1]
    if any(abs(c - s) < 0.02 for s in scene_starts):
        # Wipe bersih dari kanan dengan garis merah nipis di hadapan
        lid = f"ln{i:02d}"
        els.append(f'<div class="clip wline" id="{lid}" data-start="{c:.3f}" data-duration="0.55" data-track-index="6"></div>')
        tl.append(f'tl.fromTo("#{vid}",{{clipPath:"inset(0% 0% 0% 100%)"}},{{clipPath:"inset(0% 0% 0% 0%)",duration:.5,ease:"power3.inOut"}},{c:.3f});')
        tl.append(f'tl.fromTo("#{lid}",{{x:1080}},{{x:-8,duration:.5,ease:"power3.inOut"}},{c:.3f});')
        sfx(f"sx{i:02d}", "swish.wav", c - 0.1, 0.1, 0.6)
        cuts.append((c, "wipe"))
    else:
        cuts.append((c, "cut"))      # potongan bersih

for sc in SCENES:
    for au in [a for a in audios if a["id"].startswith(sc["id"] + "a")]:
        pass
for au in audios:
    els.append(f'<audio class="clip" id="{au["id"]}" src="assets/{au["f"].replace(".mp4", "_vo.wav")}" '
               f'data-start="{au["st"]:.3f}" data-duration="{au["d"]:.3f}" data-media-start="{au["ms"]:.3f}" data-volume="1" data-track-index="5"></audio>')

for si, sc in enumerate(SCENES):
    s0, dur, A = sc["s0"], sc["dur"], sc["anchor"]; end = s0 + dur
    groups = chunks(sc["words"])
    for gi, g in enumerate(groups):
        cid = f'{sc["id"]}c{gi}'
        a = g[0]["rs"]; b = min(g[-1]["re"] + 0.2, end)
        if gi + 1 < len(groups): b = min(b, groups[gi + 1][0]["rs"])
        spans = "".join(f'<span class="w" id="{cid}w{j}">{html.escape(w["w"].rstrip(",.").capitalize() if False else w["w"].rstrip(",."))}</span>' for j, w in enumerate(g))
        els.append(f'<div class="clip cap" id="{cid}" data-start="{a:.3f}" data-duration="{max(b-a,0.1):.3f}" data-track-index="2">{spans}</div>')
        tl.append(f'tl.fromTo("#{cid}",{{opacity:0,y:8}},{{opacity:1,y:0,duration:.2,ease:"power2.out"}},{a:.3f});')
        for j, w in enumerate(g):
            tl.append(f'tl.fromTo("#{cid}w{j}",{{backgroundSize:"0% 6px"}},{{backgroundSize:"100% 6px",duration:.18,ease:"power2.out"}},{w["rs"]:.3f});')
    if "title" in sc:
        an, l1, l2 = sc["title"]; a = A(an); tid = sc["id"] + "t"
        els.append(f'<div class="clip title" id="{tid}" data-start="{a:.3f}" data-duration="{end-a:.3f}" data-track-index="3">'
                   f'<div class="bar"></div><div class="t1">4 pilihan</div><div class="t2">WASHER &amp; DRYER</div></div>')
        tl.append(f'tl.from("#{tid}",{{clipPath:"inset(0% 100% 0% 0%)",duration:.6,ease:"power3.inOut"}},{a:.3f});')
        tl.append(f'tl.from("#{tid} .t1, #{tid} .t2",{{y:30,opacity:0,duration:.5,stagger:.1,ease:"power3.out"}},{a+0.25:.3f});')
        tl.append(f'tl.from("#{tid} .bar",{{scaleY:0,duration:.4,ease:"power3.out",transformOrigin:"50% 0%"}},{a+0.35:.3f});')
    if "badge" in sc:
        an, num, txt, _ = sc["badge"]; a = A(an); bid = sc["id"] + "b"
        els.append(f'<div class="clip badge" id="{bid}" data-start="{a:.3f}" data-duration="{end-a:.3f}" data-track-index="3">'
                   f'<div class="num"><span>0{num}</span></div><div class="hair"></div><div class="lbl"><small>MODEL</small>{html.escape(txt)}</div></div>')
        tl.append(f'tl.from("#{bid} .num span",{{yPercent:100,duration:.55,ease:"power3.out"}},{a:.3f});')
        tl.append(f'tl.from("#{bid} .hair",{{scaleY:0,duration:.45,ease:"power3.out"}},{a+0.15:.3f});')
        tl.append(f'tl.from("#{bid} .lbl",{{x:-20,opacity:0,duration:.45,ease:"power3.out"}},{a+0.25:.3f});')
    if "sub" in sc:
        an, txt = sc["sub"]; a = A(an); sid = sc["id"] + "s"
        els.append(f'<div class="clip subchip" id="{sid}" data-start="{a:.3f}" data-duration="{end-a:.3f}" data-track-index="3"><i></i>{html.escape(txt.replace("!", ""))}</div>')
        tl.append(f'tl.from("#{sid}",{{opacity:0,x:-14,duration:.4,ease:"power2.out"}},{a:.3f});')
    if "illus" in sc:
        a1 = A(sc["illus"][0]); a2 = A(sc["illus"][1]); iid = sc["id"] + "i"
        els.append(f'<div class="clip illus" id="{iid}" data-start="{a1:.3f}" data-duration="{end-a1:.3f}" data-track-index="4">'
                   f'<div class="card"><img class="stk" src="assets/ref_stack.png" alt="bertindih"><img class="sid" src="assets/ref_side.png" alt="sebelah menyebelah">'
                   f'<div class="ring r1"></div><div class="ring r2"></div>'
                   f'<div class="lab lab1">Stacking</div><div class="lab lab2">Sebelah menyebelah</div><div class="note">ilustrasi susunan</div></div></div>')
        tl.append(f'tl.from("#{iid} .card",{{y:40,opacity:0,duration:.5,ease:"power3.out"}},{a1:.3f});')
        tl.append(f'tl.fromTo("#{iid} .stk",{{opacity:0,y:30}},{{opacity:1,y:0,duration:.5,ease:"power3.out"}},{a1+0.15:.3f});')
        tl.append(f'tl.from("#{iid} .lab1",{{opacity:0,y:10,duration:.4}},{a1+0.4:.3f});')
        for k in range(2):
            tl.append(f'tl.fromTo("#{iid} .r1",{{scale:.5,opacity:.9}},{{scale:1.5,opacity:0,duration:.9,ease:"power2.out"}},{a1+0.6+k*0.7:.3f});')
        tl.append(f'tl.to("#{iid} .stk, #{iid} .lab1",{{opacity:0,duration:.3}},{a2:.3f});')
        tl.append(f'tl.fromTo("#{iid} .sid",{{opacity:0,x:40}},{{opacity:1,x:0,duration:.5,ease:"power3.out"}},{a2+0.2:.3f});')
        tl.append(f'tl.from("#{iid} .lab2",{{opacity:0,y:10,duration:.4}},{a2+0.4:.3f});')
        for k in range(int((end - a2 - 0.9) / 0.7)):
            tl.append(f'tl.fromTo("#{iid} .r2",{{scale:.5,opacity:.9}},{{scale:1.5,opacity:0,duration:.9,ease:"power2.out"}},{a2+0.7+k*0.7:.3f});')
        tl.append(f'tl.to("#{iid}",{{opacity:0,duration:.25}},{end-0.25:.3f});')
    if "chip" in sc:
        an, txt = sc["chip"]; a = A(an); cid = sc["id"] + "k"
        els.append(f'<div class="clip ctachip" id="{cid}" data-start="{a:.3f}" data-duration="{end-a:.3f}" data-track-index="3">PM Najaa sekarang <b>→</b></div>')
        tl.append(f'tl.from("#{cid}",{{clipPath:"inset(0% 100% 0% 0% round 60px)",duration:.5,ease:"power3.inOut"}},{a:.3f});')
        tl.append(f'tl.to("#{cid} b",{{x:10,duration:.4,yoyo:true,repeat:{int((end-a-0.5)/0.4)},ease:"sine.inOut"}},{a+0.5:.3f});')
    if sc.get("poll"):
        pid = sc["id"] + "p"; a = s0 + 0.15
        rows = "".join(f'<div class="opt"><span class="n">0{n}</span>{html.escape(x.title() if x != "2 IN 1" else "2 in 1")}</div>' for n, x, _ in POLL)
        els.append(f'<div class="clip poll" id="{pid}" data-start="{a:.3f}" data-duration="{end-a:.3f}" data-track-index="3">'
                   f'<div class="q">Team mana satu?</div>{rows}<div class="hint">Komen 1, 2, 3 atau 4</div></div>')
        tl.append(f'tl.from("#{pid}",{{clipPath:"inset(0% 0% 100% 0%)",duration:.6,ease:"power3.inOut"}},{a:.3f});')
        tl.append(f'tl.from("#{pid} .opt",{{opacity:0,x:-20,duration:.35,stagger:.1,ease:"power2.out"}},{a+0.3:.3f});')
    if sc.get("endcard"):
        eid = sc["id"] + "e"
        els.append(f'<div class="clip endcard" id="{eid}" data-start="{s0:.3f}" data-duration="{dur:.3f}" data-track-index="4">'
                   f'<img src="assets/lg_subscribe_badge.png" alt="LG Subscribe"><div class="pm">PM</div><div class="nm">NAJAA</div>'
                   f'<div class="bar"></div><div class="ln">untuk info lebih lanjut</div></div>')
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
  html,body {{ margin:0; background:#fff; }}
  #root {{ position:relative; width:1080px; height:1920px; overflow:hidden; background:#111; font-family:"NJ Min",sans-serif; }}
  #stage {{ position:absolute; inset:0; }}
  .clip {{ position:absolute; }}
  .shot {{ left:0; top:0; width:1080px; height:1920px; object-fit:cover; transform-origin:50% 50%; filter:saturate(.9) contrast(1.04) brightness(1.03); }}
  .grade {{ inset:0; z-index:50; pointer-events:none; background:linear-gradient(180deg,rgba(0,0,0,.28) 0%,rgba(0,0,0,0) 20%,rgba(0,0,0,0) 62%,rgba(0,0,0,.42) 100%); }}
  .wline {{ left:0; top:0; width:8px; height:1920px; background:var(--red); z-index:60; }}
  .logo {{ left:0; right:0; top:180px; z-index:80; display:flex; justify-content:center; }}
  .logo img {{ height:52px; }}
  .cap {{ left:90px; right:150px; top:1330px; z-index:70; text-align:center; font-weight:800; font-size:60px; line-height:1.18; color:#fff;
          text-shadow:0 2px 18px rgba(0,0,0,.5); letter-spacing:-.5px; }}
  .cap .w {{ display:inline-block; margin:0 8px; padding-bottom:6px; background:linear-gradient(var(--red),var(--red)) no-repeat 0 100%/0% 6px; }}
  .title {{ left:70px; top:300px; z-index:70; background:rgba(18,18,22,.38); backdrop-filter:blur(22px) saturate(1.2); -webkit-backdrop-filter:blur(22px) saturate(1.2); border:1.5px solid rgba(255,255,255,.22); padding:34px 46px 40px 58px; border-radius:6px; }}
  .title .bar {{ position:absolute; left:0; top:0; bottom:0; width:12px; background:var(--red); }}
  .title .t1 {{ font-weight:900; font-size:120px; line-height:1; color:#fff; letter-spacing:-4px; }}
  .title .t2 {{ margin-top:14px; font-weight:700; font-size:36px; letter-spacing:8px; color:rgba(255,255,255,.75); }}
  .badge {{ left:70px; top:290px; z-index:70; display:flex; align-items:center; gap:28px; color:#fff; }}
  .badge .num {{ overflow:hidden; font-weight:300; font-size:150px; line-height:1; letter-spacing:-6px; text-shadow:0 2px 20px rgba(0,0,0,.35); }}
  .badge .num span {{ display:block; }}
  .badge .hair {{ width:3px; height:120px; background:#fff; transform-origin:50% 0; }}
  .badge .lbl {{ font-weight:800; font-size:46px; letter-spacing:1px; text-shadow:0 2px 16px rgba(0,0,0,.4); }}
  .badge .lbl small {{ display:block; font-weight:700; font-size:24px; letter-spacing:8px; color:rgba(255,255,255,.75); margin-bottom:6px; }}
  .subchip {{ left:76px; top:480px; z-index:70; color:#fff; font-weight:700; font-size:32px; letter-spacing:4px; display:flex; align-items:center; gap:14px; text-shadow:0 2px 14px rgba(0,0,0,.5); }}
  .subchip i {{ width:14px; height:14px; border-radius:50%; background:var(--red); }}
  .illus {{ left:70px; right:70px; top:480px; height:780px; z-index:68; }}
  .illus .card {{ position:absolute; inset:0; background:rgba(18,18,22,.38); backdrop-filter:blur(22px) saturate(1.2); -webkit-backdrop-filter:blur(22px) saturate(1.2); border:1.5px solid rgba(255,255,255,.22); border-radius:24px; overflow:hidden; }}
  .illus .stk {{ position:absolute; left:330px; top:50px; height:600px; opacity:0; filter:drop-shadow(0 20px 30px rgba(0,0,0,.45)); }}
  .illus .sid {{ position:absolute; left:30px; top:100px; width:880px; opacity:0; filter:drop-shadow(0 20px 30px rgba(0,0,0,.45)); }}
  .illus .ring {{ position:absolute; width:140px; height:140px; border-radius:50%; border:3px solid var(--red); opacity:0; z-index:3; }}
  .illus .r1 {{ left:395px; top:273px; }} .illus .r2 {{ left:399px; top:272px; }}
  .illus .lab {{ position:absolute; left:0; right:0; text-align:center; bottom:42px; font-weight:800; font-size:44px; color:#fff; letter-spacing:-.5px; }}
  .illus .lab::after {{ content:""; display:block; width:60px; height:5px; background:var(--red); margin:12px auto 0; }}
  .illus .note {{ position:absolute; right:24px; top:18px; font-weight:700; font-size:20px; letter-spacing:3px; color:rgba(255,255,255,.55); text-transform:uppercase; }}
  .ctachip {{ left:0; right:0; margin:0 auto; width:max-content; top:330px; z-index:72; background:rgba(18,18,22,.38); backdrop-filter:blur(22px) saturate(1.2); -webkit-backdrop-filter:blur(22px) saturate(1.2); border:1.5px solid rgba(255,255,255,.22); color:#fff; font-weight:800; font-size:54px;
             padding:20px 44px 24px; border-radius:60px; }}
  .ctachip b {{ display:inline-block; color:#ff6a8f; margin-left:10px; }}
  .poll {{ left:120px; right:120px; top:280px; z-index:72; background:rgba(18,18,22,.38); backdrop-filter:blur(22px) saturate(1.2); -webkit-backdrop-filter:blur(22px) saturate(1.2); border:1.5px solid rgba(255,255,255,.22); padding:36px 44px 40px; border-radius:24px; }}
  .poll .q {{ font-weight:900; font-size:56px; color:#fff; letter-spacing:-1.5px; margin-bottom:18px; }}
  .poll .opt {{ font-weight:700; font-size:40px; color:#fff; padding:12px 0; border-top:1.5px solid rgba(255,255,255,.2); display:flex; gap:24px; }}
  .poll .opt .n {{ font-weight:300; color:#ff6a8f; width:50px; }}
  .poll .hint {{ margin-top:16px; font-weight:700; font-size:28px; letter-spacing:4px; color:rgba(255,255,255,.7); text-transform:uppercase; }}
  .endcard {{ inset:0; z-index:78; background:rgba(10,10,12,.55); backdrop-filter:blur(26px); -webkit-backdrop-filter:blur(26px); display:flex; flex-direction:column; align-items:center; justify-content:center; padding-bottom:120px; }}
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
print(f"index.html (minimal): {len(shots)} shot, {len(cuts)} potongan, durasi {TOTAL:.2f} s")
