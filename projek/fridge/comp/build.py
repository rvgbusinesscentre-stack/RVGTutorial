"""Jana index.html untuk video ALL FRIDGE PRODUCT — v2 (gaya premium/eksklusif).

Satu sumber masa: timing_words.json (masa perkataan daripada transkrip).
Semua video dibisukan; dialog datang daripada elemen <audio> berasingan,
jadi transition video tidak mengganggu lip-sync. Versi v1 di archive/v1/.
"""
import json, html

W = json.load(open("timing_words.json"))

# Pembetulan ejaan yang disahkan pengguna (2026-11-29)
FIX = {
    ("9526", "KLG"): "LG",
    ("9544", "kuahkan"): "keluarkan",
    ("9545", "The"): "dengan",
    ("9545", "KLG"): "LG",
    ("9545", "Subscribed"): "Subscribe",
    ("9547", "Najas"): "Najaa",
}

GOLD = "#E9C987"
TAIL = 0.35          # shot keluar dipanjangkan supaya transition boleh bertindih
XF = 0.34            # durasi transition masuk

# title: baris pertama putih, baris kedua emas.
SCENES = [
    dict(id="s01", name="Hook", shots=[("c9516", 0.0, 2.95)], dlg=("c9516", 0.0, 2.95),
         title=["PETI AIS", "BARU?"], title_at=0.35),
    dict(id="s02", name="Banyak model", shots=[("c9526", 0.0, 2.95)], dlg=("c9526", 0.0, 2.95),
         title=["MACAM-MACAM", "MODEL"], title_at=0.75),
    dict(id="s03", name="2 pintu", shots=[("c9528", 0.0, 1.05), ("c9552", 0.3, 1.45)], dlg=("c9528", 0.0, 1.85),
         chip="2 PINTU", chip_at=1.05),
    dict(id="s04", name="French Door", shots=[("c9531", 0.0, 0.9), ("c9550", 0.0, 1.5)], dlg=("c9531", 0.0, 1.5),
         chip="FRENCH DOOR", chip_at=0.05),
    dict(id="s05", name="Design premium", shots=[("c9536", 0.0, 3.25)], dlg=("c9536", 0.0, 3.25),
         chip="DESIGN PREMIUM", chip_at=0.6),
    dict(id="s06", name="Ruang simpanan (VO 9537)",
         shots=[("c9556", 0.0, 1.8), ("c9554", 0.0, 1.5), ("c9553", 0.3, 1.7), ("c9557", 0.5, 1.8)],
         dlg=("vo9537", 1.25, 8.05), dlg_key="9537",
         chip="IKUT KEPERLUAN KELUARGA", chip_at=3.55),
    dict(id="s07", name="Tak perlu bayar sekaligus", shots=[("c9544", 0.0, 4.05)], dlg=("c9544", 0.0, 4.05),
         title=["TAK PERLU BAYAR", "SEKALIGUS"], title_at=0.9),
    dict(id="s08", name="Ansuran LG Subscribe", shots=[("c9545", 0.0, 5.85)], dlg=("c9545", 0.0, 5.85),
         title=["ANSURAN", "BULANAN"], title_at=4.3, sublogo_at=1.0),
    dict(id="s09", name="CTA", shots=[("c9547", 0.0, 10.35)], dlg=("c9547", 0.0, 10.35),
         title=["PM NAJAA", "SEKARANG"], title_at=3.15),
    dict(id="s10", name="End card", shots=[("c9549", 1.6, 2.9)], dlg=None, endcard=True),
]

# Jenis transition mengikut urutan potongan (berselang-seli supaya tidak berulang)
XTYPES = ["zoom", "whip", "flash", "iris", "whip", "zoom", "slide", "flash", "iris", "whip",
          "zoom", "flash", "slide", "iris", "zoom"]

def ext(name):
    return "wav" if name.startswith("vo") else "mp4"

def chunks(words, maxw=3):
    out, cur = [], []
    for w in words:
        cur.append(w)
        if len(cur) >= maxw or w["w"][-1:] in ",.?!":
            out.append(cur); cur = []
    if cur: out.append(cur)
    return out

els, tl, scene_marks, cuts = [], [], [], []
shots, t = [], 0.0
for sc in SCENES:
    s0 = t
    for (f, ms, d) in sc["shots"]:
        shots.append(dict(f=f, ms=ms, d=d, st=t, sc=sc["id"])); t = round(t + d, 3)
    sc["s0"], sc["dur"] = s0, round(t - s0, 3)
    scene_marks.append((sc["id"], sc["name"], s0, sc["dur"]))
TOTAL = t

# ---- Video shots + transition ----------------------------------------------
for i, sh in enumerate(shots):
    last = i == len(shots) - 1
    d = sh["d"] + (0 if last else TAIL)
    vid = f'v{i:02d}'
    els.append(f'<video class="clip shot" id="{vid}" src="assets/{sh["f"]}.mp4" muted playsinline style="z-index:{i+1}" '
               f'data-start="{sh["st"]:.3f}" data-duration="{d:.3f}" data-media-start="{sh["ms"]:.3f}" data-track-index="0"></video>')
    # Ken Burns: drift perlahan (skala tetap 1.08 dalam CSS), arah berselang
    a, b = (-26, 26) if i % 2 == 0 else (26, -26)
    tl.append(f'tl.fromTo("#{vid}",{{yPercent:{a/19.2:.3f}}},{{yPercent:{b/19.2:.3f},duration:{d:.3f},ease:"none"}},{sh["st"]:.3f});')
    a = 1.08
    if i == 0:
        tl.append(f'tl.fromTo("#{vid}",{{filter:"blur(14px) brightness(1.6)"}},{{filter:"blur(0px) brightness(1)",duration:.45,ease:"power3.out"}},0);')
        continue
    c = sh["st"]; prev = f'v{i-1:02d}'; x = XTYPES[(i - 1) % len(XTYPES)]
    cuts.append((c, x))
    if x == "zoom":
        tl.append(f'tl.fromTo("#{vid}",{{opacity:0,filter:"blur(18px)"}},{{opacity:1,filter:"blur(0px)",duration:{XF},ease:"power3.out"}},{c:.3f});')
        tl.append(f'tl.fromTo("#{vid}",{{scale:1.35}},{{scale:{a},duration:{XF+0.1},ease:"power3.out",immediateRender:false}},{c:.3f});')
        tl.append(f'tl.to("#{prev}",{{scale:1.25,filter:"blur(10px)",duration:{XF},ease:"power2.in"}},{c:.3f});')
    elif x == "whip":
        tl.append(f'tl.fromTo("#{vid}",{{x:1080,filter:"blur(24px)"}},{{x:0,filter:"blur(0px)",duration:{XF},ease:"expo.out"}},{c:.3f});')
        tl.append(f'tl.to("#{prev}",{{x:-700,filter:"blur(24px)",duration:{XF},ease:"expo.out"}},{c:.3f});')
    elif x == "slide":
        tl.append(f'tl.fromTo("#{vid}",{{y:1920}},{{y:0,duration:{XF+0.06},ease:"expo.out"}},{c:.3f});')
        tl.append(f'tl.to("#{prev}",{{y:-500,opacity:.4,duration:{XF+0.06},ease:"expo.out"}},{c:.3f});')
    elif x == "iris":
        tl.append(f'tl.fromTo("#{vid}",{{clipPath:"circle(0% at 50% 45%)"}},{{clipPath:"circle(120% at 50% 45%)",duration:{XF+0.1},ease:"power3.inOut"}},{c:.3f});')
    elif x == "flash":
        tl.append(f'tl.fromTo("#{vid}",{{opacity:0}},{{opacity:1,duration:.06}},{c:.3f});')
        fid = f'fl{i:02d}'
        els.append(f'<div class="clip flash" id="{fid}" data-start="{c-0.12:.3f}" data-duration="0.5" data-track-index="6"></div>')
        tl.append(f'tl.fromTo("#{fid}",{{opacity:0}},{{opacity:.9,duration:.12,ease:"power2.in"}},{c-0.12:.3f});')
        tl.append(f'tl.to("#{fid}",{{opacity:0,duration:.35,ease:"power2.out"}},{c:.3f});')
    els.append(f'<audio class="clip" id="sx{i:02d}" src="assets/whoosh.wav" data-start="{max(c-0.22,0):.3f}" data-duration="0.5" data-volume="0.22" data-track-index="7"></audio>')

# ---- Dialog + sari kata + grafik ---------------------------------------------
for sc in SCENES:
    s0, dur = sc["s0"], sc["dur"]
    if sc["dlg"]:
        f, ms, me = sc["dlg"]
        key = sc.get("dlg_key", f[1:])
        els.append(f'<audio class="clip" id="{sc["id"]}a" src="assets/{f}.{ext(f)}" data-start="{s0:.3f}" data-duration="{me-ms:.3f}" '
                   f'data-media-start="{ms:.3f}" data-volume="1" data-track-index="5"></audio>')
        words = [dict(w) for w in W[key] if ms - 0.05 <= w["s"] < me]
        for w in words:
            raw = w["w"].strip(); core = raw.rstrip(",.?!"); punct = raw[len(core):]
            w["txt"] = FIX.get((key, core), core) + punct
            w["rs"] = s0 + (w["s"] - ms); w["re"] = s0 + (w["e"] - ms)
        # Gabung "macam" + "-macam" jadi satu perkataan
        merged = []
        for w in words:
            if merged and w["w"].startswith("-"):
                merged[-1]["txt"] += w["txt"]; merged[-1]["re"] = w["re"]; merged[-1]["w"] += w["w"]
            else:
                merged.append(w)
        words = merged
        groups = chunks(words)
        for gi, g in enumerate(groups):
            cid = f'{sc["id"]}c{gi}'
            a = g[0]["rs"]; b = min(g[-1]["re"] + 0.15, s0 + dur)
            if gi + 1 < len(groups): b = min(b, groups[gi + 1][0]["rs"])
            spans = "".join(f'<span class="w" id="{cid}w{j}">{html.escape(w["txt"].rstrip(",.").upper())}</span> '
                            for j, w in enumerate(g))
            els.append(f'<div class="clip cap" id="{cid}" data-start="{a:.3f}" data-duration="{b-a:.3f}" data-track-index="2">{spans}</div>')
            tl.append(f'tl.fromTo("#{cid} .w",{{y:30,opacity:0,filter:"blur(8px)"}},{{y:0,opacity:1,filter:"blur(0px)",duration:.22,stagger:.04,ease:"power3.out"}},{a:.3f});')
            for j, w in enumerate(g):
                tl.append(f'tl.to("#{cid}w{j}",{{color:"{GOLD}",scale:1.08,duration:.08,ease:"power2.out"}},{w["rs"]:.3f});')
                tl.append(f'tl.to("#{cid}w{j}",{{scale:1,duration:.15}},{w["rs"]+0.1:.3f});')
    if "title" in sc:
        a = s0 + sc["title_at"]; tid = sc["id"] + "t"
        l1, l2 = sc["title"]
        fs = min(108, int(860 / (0.8 * max(len(l1), len(l2)))))  # muat dalam 860 px
        els.append(f'<div class="clip title" id="{tid}" data-start="{a:.3f}" data-duration="{s0+dur-a:.3f}" data-track-index="3">'
                   f'<div class="mask"><div class="l1" style="font-size:{fs}px">{html.escape(l1)}</div></div>'
                   f'<div class="mask"><div class="l2" style="font-size:{fs}px">{html.escape(l2)}</div></div><div class="rule"></div></div>')
        tl.append(f'tl.from("#{tid} .l1, #{tid} .l2",{{yPercent:110,duration:.55,stagger:.1,ease:"expo.out"}},{a:.3f});')
        tl.append(f'tl.from("#{tid} .l1, #{tid} .l2",{{scaleX:1.14,duration:.9,stagger:.1,ease:"expo.out",transformOrigin:"0% 50%"}},{a:.3f});')
        tl.append(f'tl.from("#{tid} .rule",{{width:0,duration:.6,ease:"expo.out"}},{a+0.25:.3f});')
        tl.append(f'tl.fromTo("#{tid} .l2",{{backgroundPosition:"-120% 0"}},{{backgroundPosition:"220% 0",duration:1.1,ease:"power2.inOut"}},{a+0.35:.3f});')
    if "sublogo_at" in sc:
        a = s0 + sc["sublogo_at"]; sid = sc["id"] + "s"
        b = s0 + sc.get("title_at", dur)
        els.append(f'<div class="clip glass sublogo" id="{sid}" data-start="{a:.3f}" data-duration="{b-a:.3f}" data-track-index="3">'
                   f'<span>dengan</span><img src="assets/lg_subscribe_white.png" alt="LG Subscribe"></div>')
        tl.append(f'tl.fromTo("#{sid}",{{clipPath:"inset(0% 100% 0% 0% round 60px)",opacity:0}},{{clipPath:"inset(0% 0% 0% 0% round 60px)",opacity:1,duration:.6,ease:"expo.out"}},{a:.3f});')
        tl.append(f'tl.to("#{sid}",{{opacity:0,y:-20,duration:.25}},{b-0.25:.3f});')
    if "chip" in sc:
        a = s0 + sc["chip_at"]; cid = sc["id"] + "k"
        els.append(f'<div class="clip glass chip" id="{cid}" data-start="{a:.3f}" data-duration="{s0+dur-a:.3f}" data-track-index="3">'
                   f'<i></i>{html.escape(sc["chip"])}</div>')
        tl.append(f'tl.fromTo("#{cid}",{{clipPath:"inset(0% 100% 0% 0% round 60px)",x:-30}},{{clipPath:"inset(0% 0% 0% 0% round 60px)",x:0,duration:.55,ease:"expo.out"}},{a:.3f});')
        tl.append(f'tl.from("#{cid} i",{{scale:0,duration:.3,ease:"back.out(3)"}},{a+0.2:.3f});')
    if sc.get("endcard"):
        eid = sc["id"] + "e"
        els.append(f'<div class="clip endcard" id="{eid}" data-start="{s0:.3f}" data-duration="{dur:.3f}" data-track-index="4">'
                   f'<div class="ec-k">PM</div><div class="ec-n"><span>NAJAA</span></div><div class="ec-r"></div>'
                   f'<div class="ec-s">Survey ikut bajet rumah korang</div></div>')
        tl.append(f'tl.from("#{eid}",{{opacity:0,duration:.4}},{s0:.3f});')
        tl.append(f'tl.from("#{eid} .ec-k",{{y:30,opacity:0,scaleX:1.6,duration:.6,ease:"expo.out"}},{s0+0.15:.3f});')
        tl.append(f'tl.from("#{eid} .ec-n span",{{yPercent:110,duration:.7,ease:"expo.out"}},{s0+0.25:.3f});')
        tl.append(f'tl.fromTo("#{eid} .ec-n span",{{backgroundPosition:"-120% 0"}},{{backgroundPosition:"220% 0",duration:1.3,ease:"power2.inOut"}},{s0+0.7:.3f});')
        tl.append(f'tl.from("#{eid} .ec-r",{{width:0,duration:.7,ease:"expo.out"}},{s0+0.5:.3f});')
        tl.append(f'tl.from("#{eid} .ec-s",{{y:20,opacity:0,filter:"blur(8px)",duration:.5,ease:"power3.out"}},{s0+0.7:.3f});')
        els.append(f'<audio class="clip" id="ecsx" src="assets/shine.wav" data-start="{s0+0.7:.3f}" data-duration="0.9" data-volume="0.25" data-track-index="7"></audio>')

# ---- Lapisan tetap: gred, logo ----------------------------------------------
els.append(f'<div class="clip grade" id="grade" data-start="0" data-duration="{TOTAL:.3f}" data-track-index="1"></div>')
els.append(f'<div class="clip logo" id="logo" data-start="0" data-duration="{TOTAL:.3f}" data-track-index="8">'
           f'<div class="lw"><img src="assets/lg_subscribe_white.png" alt="LG Subscribe"><div class="sheen"></div></div></div>')
tl.append('tl.fromTo("#logo .lw",{clipPath:"inset(0% 100% 0% 0%)",opacity:0},{clipPath:"inset(0% 0% 0% 0%)",opacity:1,duration:.8,ease:"expo.out"},0.1);')
els.append('<audio class="clip" id="logosx" src="assets/shine.wav" data-start="0.300" data-duration="0.9" data-volume="0.18" data-track-index="7"></audio>')
tl.append('tl.set("#logo .sheen",{xPercent:-120},0);')
for at in [0.5, SCENES[7]["s0"] + 1.1, SCENES[8]["s0"] + 3.15, SCENES[9]["s0"] + 0.6]:
    tl.append(f'tl.fromTo("#logo .sheen",{{xPercent:-120}},{{xPercent:120,duration:.9,ease:"power2.inOut"}},{at:.3f});')
ec = SCENES[9]["s0"]
tl.append(f'tl.to("#logo",{{y:210,scale:1.6,duration:.7,ease:"expo.inOut"}},{ec:.3f});')
tl.append(f'tl.fromTo("#v{len(shots)-1:02d}",{{y:0,scale:1.08}},{{y:160,scale:1.24,duration:.9,ease:"expo.inOut"}},{ec:.3f});')

json.dump([dict(id=i, name=n, start=round(s, 3), dur=d) for i, n, s, d in scene_marks],
          open("scenes.json", "w"), indent=1, ensure_ascii=False)
json.dump([dict(t=round(c, 3), type=x) for c, x in cuts], open("cuts.json", "w"), indent=1)

page = f"""<!doctype html>
<html><head><meta charset="utf-8">
<style>
  @font-face {{ font-family:"NJ Display"; src:url("assets/fonts/InterDisplay-Bold.otf"); font-weight:700; }}
  @font-face {{ font-family:"NJ Display"; src:url("assets/fonts/InterDisplay-ExtraBold.otf"); font-weight:800; }}
  @font-face {{ font-family:"NJ Display"; src:url("assets/fonts/InterDisplay-Black.otf"); font-weight:900; }}
  :root {{ --gold:{GOLD}; --gold2:#B8893E; }}
  html,body {{ margin:0; background:#000; }}
  #root {{ position:relative; width:1080px; height:1920px; overflow:hidden; background:#000;
          font-family:"NJ Display",sans-serif; }}
  .clip {{ position:absolute; }}
  .shot {{ inset:0; width:1080px; height:1920px; object-fit:cover; transform-origin:50% 45%; }}
  /* Gred eksklusif: gelap di atas/bawah + vignette + kehangatan lembut */
  .grade {{ inset:0; z-index:50; pointer-events:none;
           background:
             linear-gradient(180deg,rgba(0,0,0,.62) 0%,rgba(0,0,0,.25) 22%,rgba(0,0,0,0) 34%,rgba(0,0,0,0) 58%,rgba(0,0,0,.55) 82%,rgba(0,0,0,.7) 100%),
             radial-gradient(ellipse 85% 70% at 50% 48%,rgba(0,0,0,0) 55%,rgba(0,0,0,.45) 100%),
             linear-gradient(0deg,rgba(255,190,110,.05),rgba(255,190,110,.05)); }}
  .flash {{ inset:0; z-index:60; background:radial-gradient(ellipse at 50% 45%,#fff 0%,#FFF2D6 55%,#F3D9A4 100%); opacity:0; }}
  /* Logo LG Subscribe: atas tengah, di bawah zon tab TikTok */
  .logo {{ left:0; right:0; top:190px; height:66px; z-index:80; display:flex; justify-content:center; transform-origin:50% 50%; }}
  .logo .lw {{ position:relative; height:58px; overflow:hidden; }}
  .logo img {{ height:58px; display:block; filter:drop-shadow(0 4px 14px rgba(0,0,0,.55)); }}
  .logo .sheen {{ position:absolute; inset:0;
                 background:linear-gradient(100deg,rgba(255,255,255,0) 35%,rgba(255,236,190,1) 50%,rgba(255,255,255,0) 65%);
                 -webkit-mask:url(assets/lg_subscribe_white.png) center/100% 100% no-repeat;
                 mask:url(assets/lg_subscribe_white.png) center/100% 100% no-repeat; }}
  /* Sari kata */
  .cap {{ left:80px; right:140px; top:1290px; text-align:center; font-weight:800; font-size:70px;
          line-height:1.1; color:#fff; z-index:70;
          -webkit-text-stroke:8px rgba(0,0,0,.85); paint-order:stroke fill;
          text-shadow:0 8px 24px rgba(0,0,0,.55); }}
  .cap .w {{ display:inline-block; }}
  /* Tajuk: baris 1 putih, baris 2 emas berkilau */
  .title {{ left:70px; right:140px; top:330px; z-index:70; }}
  .title .mask {{ overflow:hidden; padding:4px 0 8px; }}
  .title .l1, .title .l2 {{ font-weight:900; font-size:108px; line-height:.98; letter-spacing:-2px; white-space:nowrap; }}
  .title .l1 {{ color:#fff; text-shadow:0 6px 30px rgba(0,0,0,.5); }}
  .title .l2 {{ background:linear-gradient(100deg,var(--gold2) 0%,var(--gold) 35%,#FFF6DD 50%,var(--gold) 65%,var(--gold2) 100%);
               background-size:200% 100%; background-position:-120% 0;
               -webkit-background-clip:text; background-clip:text; color:transparent;
               filter:drop-shadow(0 6px 22px rgba(0,0,0,.55)); }}
  .title .rule {{ width:180px; height:6px; margin-top:16px; background:linear-gradient(90deg,var(--gold),rgba(233,201,135,0)); }}
  /* Kaca untuk chip & logo kecil */
  .glass {{ background:rgba(12,12,14,.5); backdrop-filter:blur(16px) saturate(1.3); -webkit-backdrop-filter:blur(16px) saturate(1.3);
           border:2px solid rgba(233,201,135,.75); border-radius:60px; box-shadow:0 12px 40px rgba(0,0,0,.35); z-index:70; }}
  .chip {{ left:70px; top:340px; color:#fff; font-weight:800; font-size:54px; letter-spacing:3px;
          padding:18px 36px 20px 30px; display:flex; align-items:center; gap:20px; white-space:nowrap; }}
  .chip i {{ width:18px; height:18px; border-radius:50%; background:var(--gold); box-shadow:0 0 16px var(--gold); }}
  .sublogo {{ left:70px; top:340px; color:#fff; font-weight:700; font-size:44px; padding:16px 34px;
             display:flex; align-items:center; gap:18px; }}
  .sublogo img {{ height:42px; }}
  /* End card */
  .endcard {{ inset:0; z-index:75; display:flex; flex-direction:column; align-items:center; padding-top:540px;
             background:linear-gradient(180deg,rgba(0,0,0,.85) 0%,rgba(0,0,0,.72) 38%,rgba(0,0,0,.1) 60%,rgba(0,0,0,0) 100%); color:#fff; }}
  .ec-k {{ font-size:56px; font-weight:800; letter-spacing:22px; color:#fff; margin-left:22px; }}
  .ec-n {{ overflow:hidden; padding:0 10px 10px; }}
  .ec-n span {{ display:block; font-size:230px; font-weight:900; line-height:.95; letter-spacing:-6px;
               background:linear-gradient(100deg,var(--gold2) 0%,var(--gold) 35%,#FFF6DD 50%,var(--gold) 65%,var(--gold2) 100%);
               background-size:200% 100%; -webkit-background-clip:text; background-clip:text; color:transparent; }}
  .ec-r {{ width:420px; height:4px; background:linear-gradient(90deg,rgba(233,201,135,0),var(--gold),rgba(233,201,135,0)); margin:18px 0 26px; }}
  .ec-s {{ font-size:50px; font-weight:700; letter-spacing:1px; }}
</style></head>
<body>
<div id="root" data-composition-id="root" data-width="1080" data-height="1920" data-duration="{TOTAL:.3f}">
{chr(10).join(els)}
</div>
<script src="assets/gsap.min.js"></script>
<script>
  gsap.set(".shot",{{scale:1.08}});
  gsap.set("#logo .sheen",{{xPercent:-120}});
  const tl = gsap.timeline({{ paused: true }});
{chr(10).join("  " + x for x in tl)}
  window.__timelines = window.__timelines || {{}};
  window.__timelines["root"] = tl;
</script>
</body></html>
"""
open("index.html", "w").write(page)
print(f"index.html v2: {len(els)} elemen, {len(cuts)} transition, durasi {TOTAL:.2f} s")
for c, x in cuts:
    print(f"  cut {c:6.2f} {x}")
