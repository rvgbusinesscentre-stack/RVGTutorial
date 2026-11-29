"""Jana index.html untuk video ALL FRIDGE PRODUCT.

Satu sumber masa: timing_words.json (masa perkataan daripada transkrip).
Semua video dibisukan; dialog datang daripada elemen <audio> berasingan.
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
# Perlu disahkan semula di storyboard
VERIFY = {("9537", "membuat")}

# ---- Susunan scene ----------------------------------------------------------
# Setiap scene: senarai shot video (fail, media_start, durasi) dan dialog
# (klip audio, media_start, media_end). Durasi scene = jumlah shot.
SCENES = [
    dict(id="s01", name="Hook", shots=[("c9516", 0.0, 2.95)], dlg=("c9516", 0.0, 2.95),
         title="PETI AIS\nBARU?", title_at=0.15),
    dict(id="s02", name="Banyak model", shots=[("c9526", 0.0, 2.95)], dlg=("c9526", 0.0, 2.95),
         title="MACAM-MACAM\nMODEL", title_at=0.75),
    dict(id="s03", name="2 pintu", shots=[("c9528", 0.0, 1.05), ("c9552", 0.3, 1.45)], dlg=("c9528", 0.0, 1.85),
         chip="2 PINTU", chip_at=1.05),
    dict(id="s04", name="French Door", shots=[("c9531", 0.0, 0.9), ("c9550", 0.0, 1.5)], dlg=("c9531", 0.0, 1.5),
         chip="FRENCH DOOR", chip_at=0.0),
    dict(id="s05", name="Design premium", shots=[("c9536", 0.0, 3.25)], dlg=("c9536", 0.0, 3.25),
         chip="DESIGN PREMIUM", chip_at=0.6),
    dict(id="s06", name="Ruang simpanan (VO 9537)",
         shots=[("c9556", 0.0, 1.8), ("c9554", 0.0, 1.5), ("c9553", 0.3, 1.7), ("c9557", 0.5, 1.8)],
         dlg=("vo9537", 1.25, 8.05), dlg_key="9537",
         chip="IKUT KEPERLUAN KELUARGA", chip_at=3.55),
    dict(id="s07", name="Tak perlu bayar sekaligus", shots=[("c9544", 0.0, 4.05)], dlg=("c9544", 0.0, 4.05),
         title="TAK PERLU BAYAR\nSEKALIGUS", title_at=0.9),
    dict(id="s08", name="Ansuran LG Subscribe", shots=[("c9545", 0.0, 5.85)], dlg=("c9545", 0.0, 5.85),
         title="ANSURAN\nBULANAN", title_at=4.3, sub="dengan LG Subscribe", sub_at=1.0),
    dict(id="s09", name="CTA", shots=[("c9547", 0.0, 10.35)], dlg=("c9547", 0.0, 10.35),
         title="PM NAJAA\nSEKARANG", title_at=3.15),
    dict(id="s10", name="End card", shots=[("c9549", 1.6, 2.6)], dlg=None, endcard=True),
]

def ext(name):
    return "wav" if name.startswith("vo") else "mp4"

def chunks(words, maxw=3):
    """Pecah perkataan kepada kumpulan kecil; putus pada tanda baca."""
    out, cur = [], []
    for w in words:
        cur.append(w)
        if len(cur) >= maxw or w["w"][-1:] in ",.?!":
            out.append(cur); cur = []
    if cur: out.append(cur)
    return out

els, tl, scene_marks, t = [], [], [], 0.0
for sc in SCENES:
    s0 = t
    dur = round(sum(d for _, _, d in sc["shots"]), 3)
    scene_marks.append((sc["id"], sc["name"], s0, dur))
    # Shot video (senyap)
    st = s0
    for i, (f, ms, d) in enumerate(sc["shots"]):
        els.append(f'<video class="clip shot" id="{sc["id"]}v{i}" src="assets/{f}.mp4" muted playsinline '
                   f'data-start="{st:.3f}" data-duration="{d:.3f}" data-media-start="{ms:.3f}" data-track-index="0"></video>')
        st += d
    # Dialog
    if sc["dlg"]:
        f, ms, me = sc["dlg"]
        key = sc.get("dlg_key", f[1:])
        els.append(f'<audio class="clip" id="{sc["id"]}a" src="assets/{f}.{ext(f)}" data-start="{s0:.3f}" data-duration="{me-ms:.3f}" '
                   f'data-media-start="{ms:.3f}" data-volume="1" data-track-index="5"></audio>')
        words = [dict(w) for w in W[key] if ms - 0.05 <= w["s"] < me]
        for w in words:
            raw = w["w"].strip()
            core = raw.rstrip(",.?!"); punct = raw[len(core):]
            w["txt"] = FIX.get((key, core), core) + punct
            w["verify"] = (key, core) in VERIFY
            w["rs"] = s0 + (w["s"] - ms); w["re"] = s0 + (w["e"] - ms)
        for gi, g in enumerate(chunks(words)):
            cid = f'{sc["id"]}c{gi}'
            a = g[0]["rs"]; b = min(g[-1]["re"] + 0.15, s0 + dur)
            if gi + 1 < len(chunks(words)):
                b = min(b, chunks(words)[gi + 1][0]["rs"])
            spans = "".join(
                f'<span class="w{" vf" if w["verify"] else ""}" id="{cid}w{j}">{html.escape(w["txt"].rstrip(",.").upper())}</span> '
                for j, w in enumerate(g))
            els.append(f'<div class="clip cap" id="{cid}" data-start="{a:.3f}" data-duration="{b-a:.3f}" data-track-index="2">{spans}</div>')
            tl.append(f'tl.fromTo("#{cid}",{{y:24,opacity:0,scale:.92}},{{y:0,opacity:1,scale:1,duration:.16,ease:"back.out(2)"}},{a:.3f});')
            for j, w in enumerate(g):
                tl.append(f'tl.to("#{cid}w{j}",{{color:"#FFD400",duration:.05}},{w["rs"]:.3f});')
    # Tajuk besar
    if "title" in sc:
        a = s0 + sc["title_at"]; tid = sc["id"] + "t"
        lines = "".join(f'<span class="tl">{html.escape(l)}</span>' for l in sc["title"].split("\n"))
        els.append(f'<div class="clip title" id="{tid}" data-start="{a:.3f}" data-duration="{s0+dur-a:.3f}" data-track-index="3">{lines}</div>')
        tl.append(f'tl.from("#{tid} .tl",{{scaleX:0,opacity:0,duration:.28,stagger:.08,ease:"power3.out"}},{a:.3f});')
    if "sub" in sc:
        a = s0 + sc["sub_at"]; sid = sc["id"] + "s"
        b = s0 + sc.get("title_at", dur)
        els.append(f'<div class="clip sub" id="{sid}" data-start="{a:.3f}" data-duration="{b-a:.3f}" data-track-index="3">{html.escape(sc["sub"])}</div>')
        tl.append(f'tl.from("#{sid}",{{y:-20,opacity:0,duration:.25,ease:"power2.out"}},{a:.3f});')
    if "chip" in sc:
        a = s0 + sc["chip_at"]; cid = sc["id"] + "k"
        els.append(f'<div class="clip chip" id="{cid}" data-start="{a:.3f}" data-duration="{s0+dur-a:.3f}" data-track-index="3">{html.escape(sc["chip"])}</div>')
        tl.append(f'tl.from("#{cid}",{{x:-80,opacity:0,duration:.25,ease:"power3.out"}},{a:.3f});')
    if sc.get("endcard"):
        eid = sc["id"] + "e"
        els.append(f'<div class="clip endcard" id="{eid}" data-start="{s0:.3f}" data-duration="{dur:.3f}" data-track-index="4">'
                   f'<div class="ec-k">PM</div><div class="ec-n">NAJAA</div>'
                   f'<div class="ec-s">Survey ikut bajet rumah korang</div></div>')
        tl.append(f'tl.from("#{eid} > div",{{y:40,opacity:0,duration:.3,stagger:.12,ease:"power3.out"}},{s0+0.1:.3f});')
    t = round(s0 + dur, 3)

TOTAL = t
json.dump([dict(id=i, name=n, start=round(s, 3), dur=d) for i, n, s, d in scene_marks],
          open("scenes.json", "w"), indent=1, ensure_ascii=False)

page = f"""<!doctype html>
<html><head><meta charset="utf-8">
<style>
  @font-face {{ font-family:"NJ Display"; src:url("assets/fonts/InterDisplay-Bold.otf"); font-weight:700; }}
  @font-face {{ font-family:"NJ Display"; src:url("assets/fonts/InterDisplay-ExtraBold.otf"); font-weight:800; }}
  @font-face {{ font-family:"NJ Display"; src:url("assets/fonts/InterDisplay-Black.otf"); font-weight:900; }}
  :root {{ --red:#C8102E; --yellow:#FFD400; --ink:#111; }}
  html,body {{ margin:0; background:#000; }}
  #root {{ position:relative; width:1080px; height:1920px; overflow:hidden; background:#000;
          font-family:"NJ Display",sans-serif; }}
  .clip {{ position:absolute; }}
  .shot {{ inset:0; width:1080px; height:1920px; object-fit:cover; }}
  /* Sari kata: di atas zon UI bawah platform (~380px) */
  .cap {{ left:90px; right:150px; top:1300px; text-align:center; font-weight:900; font-size:76px;
          line-height:1.08; color:#fff; letter-spacing:-.5px;
          -webkit-text-stroke:10px #000; paint-order:stroke fill;
          text-shadow:0 6px 18px rgba(0,0,0,.45); }}
  .cap .vf {{ outline:6px dashed #00E5FF; outline-offset:4px; }}
  /* Tajuk: zon atas, di bawah UI atas platform (~180px) */
  .title {{ left:70px; right:150px; top:210px; display:flex; flex-direction:column; align-items:flex-start; gap:10px; }}
  .title .tl {{ display:inline-block; transform-origin:left center; background:var(--red); color:#fff;
               font-weight:900; font-size:104px; line-height:1; padding:14px 26px 18px; letter-spacing:-2px; }}
  .sub {{ left:70px; top:210px; background:#fff; color:var(--ink); font-weight:800; font-size:52px; padding:12px 24px; }}
  .chip {{ left:70px; top:230px; background:var(--yellow); color:var(--ink); font-weight:900; font-size:72px;
          padding:14px 28px 16px; letter-spacing:-1px; }}
  .endcard {{ inset:0; background:linear-gradient(0deg,rgba(0,0,0,0) 55%,rgba(0,0,0,.72) 85%);
             display:flex; flex-direction:column; justify-content:flex-start; align-items:center; padding-top:200px; color:#fff; }}
  .ec-k {{ font-size:64px; font-weight:800; letter-spacing:8px; }}
  .ec-n {{ font-size:200px; font-weight:900; line-height:.9; color:#fff; background:var(--red); padding:10px 40px 24px; letter-spacing:-4px; }}
  .ec-s {{ margin-top:28px; font-size:54px; font-weight:700; }}
</style></head>
<body>
<div id="root" data-composition-id="root" data-width="1080" data-height="1920" data-duration="{TOTAL:.3f}">
{chr(10).join(els)}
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
print(f"index.html: {len(els)} elemen, durasi {TOTAL:.2f} s")
for i, n, s, d in scene_marks:
    print(f"  {i} {s:6.2f}–{s+d:6.2f}  {n}")
