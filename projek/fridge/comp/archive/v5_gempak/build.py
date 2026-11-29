"""Jana index.html untuk video ALL FRIDGE PRODUCT — v4 (klip susunan pengguna) / v3 (pace laju, gempak, eksklusif).

Perubahan daripada v2 (archive/v2/):
- Jeda senyap antara ayat dibuang (atas permintaan pengguna: pace lebih laju);
  potongan dalam klip yang sama ditutup dengan punch-in zoom.
- Segmen SIDE BY SIDE baharu (IMG_9530 + IMG_9553).
- B-roll dipercepat 1.4x; CTA jadi montaj laju.
- Transition baharu: spin, zoom-through, whip mendatar/menegak, flash emas, iris.
- Tajuk kinetik huruf demi huruf + impact (boom, gegaran kamera, kilatan emas).
- Sari kata gaya karaoke: setiap perkataan muncul ketika disebut.

Satu sumber masa: timing_words.json. Video dibisukan; dialog datang daripada
elemen <audio> yang dipotong pada sempadan perkataan yang sama dengan video.
"""
import json, html

W = json.load(open("timing_words.json"))
SIL = json.load(open("timing_silence.json"))  # senyap sebenar dalam audio
W.update(json.load(open("timing_words_u.json"))); SIL.update(json.load(open("timing_silence_u.json")))

FIX = {  # pembetulan ejaan yang disahkan pengguna (2026-11-29)
    ("9526", "KLG"): "LG", ("9544", "kuahkan"): "keluarkan", ("9545", "The"): "dengan",
    ("9545", "KLG"): "LG", ("9545", "Subscribed"): "Subscribe", ("9547", "Najas"): "Najaa",
    ("intro", "Ejap"): "Eh jap", ("v9", "survei"): "survey",   # ejaan sari kata pilihan pengguna
}
GOLD = "#E9C987"
PRE, POST = 0.04, 0.06   # nafas yang dikekalkan sebelum/selepas ucapan
TAIL = 0.30       # shot keluar dipanjangkan untuk transition bertindih
XF = 0.28         # durasi transition

# vis: senarai (anchor, sumber). anchor: 0 / saat dalam scene / "w:perkataan" / "end".
# sumber: "sync" (video klip dialog itu sendiri) atau (fail, media_start).
SCENES = [  # v4b: ikut susunan klip pengguna (raw/upload_1); v4_s ganti v3
    dict(id="s01", name="Hook (intro)", dlg=("u_intro_crop", "intro", 0.0, 3.39), vis=[(0, "sync")],
         title=("w:peti", ["PETI AIS", "BARU?"]), tail=0.08),
    dict(id="s02", name="Banyak model (video_1)", dlg=("u_video_1", "video_1", 0.0, 3.0), vis=[(0, "sync")],
         title=("w:macam-macam", ["MACAM-MACAM", "MODEL"]), tail=0.1),
    dict(id="s03", name="2 pintu (v2)", dlg=("u_v2", "v2", 0.0, 2.9), vis=[(0, "sync")],
         chip=("w:dua", "2 PINTU"), tail=0.8),
    dict(id="s04", name="Side by side (v4_ss 4K, ganti v4_s/v3)", dlg=("u_v4_ss", "v4_ss", 0.0, 2.72), vis=[(0, "sync")],
         chip=("w:side", "SIDE BY SIDE"), tail=1.1),
    dict(id="s05", name="French Door (v4)", dlg=("u_v4", "v4", 0.0, 3.1), vis=[(0, "sync")],
         chip=("w:french", "FRENCH DOOR"), tail=1.1),
    dict(id="s06", name="Design premium (v5)", dlg=("u_v5", "v5", 0.0, 3.45), vis=[(0, "sync")],
         chip=("w:design", "DESIGN PREMIUM"), tail=0.3, keep_pauses=True),
    dict(id="s07", name="Ruang simpanan (v5_s, ganti v6)", dlg=("u_v5_s", "v5_s", 0.0, 3.28), vis=[(0, "sync")], tail=0.0),
    dict(id="s07b", name="Ruang simpanan (v5ss, ganti v6)", dlg=("u_v5ss", "v5ss", 0.142, 3.45),
         vis=[(0, "sync"), ("w:simpan", ("c9554_x14", 0.0)), ("w:pun", ("c9550_x14", 0.5))],  # kurangkan shot dalam side by side
         chip=("w:keluarga", "IKUT KEPERLUAN KELUARGA"), tail=0.08),
    dict(id="s08", name="Tak perlu bayar sekaligus (v7)", dlg=("u_v7", "v7", 0.0, 4.2),
         vis=[(0, ("c9556_x14", 0.0)), ("w:keluarkan", ("c9547_x14", 2.6)), ("w:ribuan", ("c9557_x14", 1.2))],  # shutter di belakang penyampai: visual diganti B-roll   # cutaway 9549 (pegang kepala) dibuang atas permintaan pengguna
         title=("w:tak", ["TAK PERLU BAYAR", "SEKALIGUS"]), tail=0.1),
    dict(id="s09", name="Ansuran LG Subscribe (v8)", dlg=("u_v8", "v8", 0.0, 5.36), vis=[(0, "sync")],
         sublogo="w:dengan", title=("w:ansuran", ["ANSURAN", "BULANAN"]), tail=0.12),
    dict(id="s10", name="CTA (v9)", dlg=("u_v9", "v9", 0.0, 4.92), vis=[(0, "sync")],
         title=("w:pm", ["PM NAJAA", "SEKARANG"]), tail=0.06),
    dict(id="s11", name="CTA (v10)", dlg=("u_v10", "v10", 0.0, 4.39),
         vis=[(0, "sync"), ("w:lama", ("c9555_x14", 0.3)), ("w:nak", ("c9526_x14", 3.3))],  # tutup kamera ke siling
         chip=("w:jangan", "JANGAN TUNGGU ROSAK"), tail=0.15),
    dict(id="s12", name="End card", dlg=None, dur=2.4, vis=[(0, ("c9547_x14", 4.6))], endcard=True)  # footage akhir ditukar (permintaan pengguna),
]
XTYPES = ["spin", "whip", "zoomthru", "flash", "whipv", "iris", "zoom", "whip", "flash", "spin",
          "zoomthru", "whipv", "iris", "flash", "zoom", "whip", "spin", "zoomthru", "flash", "whipv"]

def ext(n): return "wav" if n.startswith("vo") else "mp4"

# ---- Bina garis masa ----------------------------------------------------------
shots, audios, words_out, marks, extras = [], [], [], [], []
t = 0.0
for sc in SCENES:
    s0 = t
    segs, words = [], []
    if sc["dlg"]:
        f, key, ms, me = sc["dlg"]
        ws = [dict(w) for w in W[key] if ms - 0.05 <= w["s"] < me]
        merged = []
        for w in ws:  # gabung "macam" + "-macam"
            raw = w["w"].strip(); core = raw.rstrip(",.?!")
            w["txt"] = FIX.get((key, core), core) + raw[len(core):]
            if merged and raw.startswith("-"):
                merged[-1]["txt"] += w["txt"]; merged[-1]["e"] = w["e"]
            else:
                merged.append(w)
        ws = merged
        # Segmen audio: julat [ms, me] tolak senyap sebenar (timing_silence.json)
        segs, cur = [], ms
        sil = SIL.get(key, [])
        if sc.get("keep_pauses"):   # kekalkan jeda dalaman; buang senyap di awal/hujung sahaja
            sil = [x for x in sil if x[0] <= ms + 0.01 or x[1] >= me - 0.01]
        for sa, sb in sil:
            sa2, sb2 = sa + POST, sb - PRE          # simpan sedikit nafas di tepi
            if sa <= cur + 0.01: sa2 = cur                # senyap di awal: tiada nafas dikekalkan
            if sb2 <= cur or sa2 >= me:
                if sa2 >= me: break
                continue
            if sa2 > cur + 0.05: segs.append([cur, min(sa2, me)])
            cur = max(cur, sb2)
        if me > cur + 0.25: segs.append([cur, me])   # elak segmen kecil di hujung
        ot = s0
        for sg in segs:
            sg.append(ot); ot += sg[1] - sg[0]
        speech_end = ot
        def m2o(tm):
            for a_, b_, o_ in segs:
                if tm < a_: return o_                 # dalam jeda yang dibuang -> segmen seterusnya
                if tm <= b_: return o_ + (tm - a_)
            return speech_end
        for w in ws:
            w["rs"] = m2o(w["s"]); w["re"] = max(m2o(w["e"]), w["rs"] + 0.08)
        words = [w for w in ws if "rs" in w]
        for k, (a_, b_, o_) in enumerate(segs):
            audios.append(dict(id=f'{sc["id"]}a{k}', f=f"{f}.{ext(f)}", st=o_, d=b_ - a_, ms=a_))
        dur = speech_end - s0 + sc.get("tail", 0.1)
    else:
        dur = sc["dur"]
    sc["s0"], sc["dur"], sc["words"], sc["segs"] = s0, round(dur, 3), words, segs

    def anchor(an, s0=s0, dur=dur, segs=segs, words=words, sc=sc):
        if an == 0 or an is None: return s0
        if isinstance(an, (int, float)): return s0 + an
        if an == "end": return (segs[-1][2] + segs[-1][1] - segs[-1][0]) if segs else s0 + dur
        key = an[2:].lower()
        for w in words:
            if w["txt"].lower().rstrip(",.?!") == key: return w["rs"] - 0.03
        raise KeyError(f'{sc["id"]}: anchor {an} tidak dijumpai')
    sc["anchor"] = anchor

    vis = sc["vis"]
    if isinstance(vis, str) and vis.startswith("even:"):
        items = json.loads(vis[5:]); n = len(items); step = dur / n
        vis = [(i * step, tuple(it)) for i, it in enumerate(items)]
    pts = [(max(s0, anchor(an)), src) for an, src in vis] + [(s0 + dur, None)]
    for (st, src), (en, _) in zip(pts, pts[1:]):
        if en - st < 0.05: continue
        if src == "sync":
            # Satu shot bagi setiap segmen audio dalam julat [st, en): potongan lompat
            for a_, b_, o_ in segs:
                lo, hi = max(st, o_), min(en, o_ + (b_ - a_))
                if hi - lo > 0.02:
                    shots.append(dict(f=sc["dlg"][0], ms=a_ + (lo - o_), st=lo, d=hi - lo, sc=sc["id"], sync=True))
            last_end = max((o_ + b_ - a_ for a_, b_, o_ in segs), default=st)
            if en > last_end + 0.02 and st < en and en - max(st, last_end) < 0.3 and shots and shots[-1]["sc"] == sc["id"]:
                shots[-1]["d"] += en - max(st, last_end)       # ekor pendek: panjangkan shot terakhir
            elif en > last_end + 0.02 and st < en:  # ekor selepas ucapan
                a_, b_, o_ = segs[-1]; lo = max(st, last_end)
                shots.append(dict(f=sc["dlg"][0], ms=b_ + (lo - last_end), st=lo, d=en - lo, sc=sc["id"], sync=True))
        else:
            shots.append(dict(f=src[0], ms=src[1], st=st, d=en - st, sc=sc["id"], sync=False))
    marks.append((sc["id"], sc["name"], s0, sc["dur"]))
    t = round(s0 + dur, 3)
TOTAL = t
# Gabung shot bersambung (fail sama, media berterusan) supaya tiada lompatan
_m = []
for sh in shots:
    if _m and _m[-1]["f"] == sh["f"] and abs(sh["ms"] - (_m[-1]["ms"] + _m[-1]["d"])) < 0.05 and abs(sh["st"] - (_m[-1]["st"] + _m[-1]["d"])) < 0.01:
        _m[-1]["d"] += sh["d"]
    else:
        _m.append(sh)
shots = _m

els, tl, cuts, impacts = [], [], [], []
def sfx(id_, f, at, vol, d=0.9):
    els.append(f'<audio class="clip" id="{id_}" src="assets/{f}" data-start="{max(at,0):.3f}" data-duration="{d}" data-volume="{vol}" data-track-index="7"></audio>')

# ---- Shot video + transition -------------------------------------------------
xi = 0
for i, sh in enumerate(shots):
    last = i == len(shots) - 1
    d = sh["d"] + (0 if last else TAIL)
    vid = f'v{i:02d}'
    els.append(f'<video class="clip shot" id="{vid}" src="assets/{sh["f"]}.mp4" muted playsinline style="z-index:{i+1}" '
               f'data-start="{sh["st"]:.3f}" data-duration="{d:.3f}" data-media-start="{sh["ms"]:.3f}" data-track-index="0"></video>')
    a, b = (-1.2, 1.2) if i % 2 == 0 else (1.2, -1.2)
    tl.append(f'tl.fromTo("#{vid}",{{yPercent:{a}}},{{yPercent:{b},duration:{d:.3f},ease:"none"}},{sh["st"]:.3f});')
    if i == 0:
        tl.append(f'tl.fromTo("#{vid}",{{filter:"blur(16px) brightness(1.8)",scale:1.35}},{{filter:"blur(0px) brightness(1)",scale:1.08,duration:.5,ease:"expo.out"}},0);')
        impacts.append(0.0)
        continue
    c = sh["st"]; prev = shots[i - 1]; pv = f'v{i-1:02d}'
    # Potongan lompat dalam klip sama: punch-in tanpa animasi
    if prev["f"] == sh["f"] and abs(sh["ms"] - (prev["ms"] + prev["d"])) < 0.05:
        cuts.append((c, "seamless")); continue          # media bersambung: tiada potongan kelihatan
    if sh["sync"] and prev["sync"] and prev["sc"] == sh["sc"] and prev["f"] == sh["f"]:
        tl.append(f'tl.set("#{vid}",{{scale:{1.24 if i % 2 else 1.08}}},{c:.3f});')
        cuts.append((c, "punch")); continue
    x = XTYPES[xi % len(XTYPES)]; xi += 1
    cuts.append((c, x))
    if x == "spin":
        tl.append(f'tl.fromTo("#{vid}",{{rotation:-14,scale:1.55,opacity:0,filter:"blur(20px)"}},{{rotation:0,scale:1.08,opacity:1,filter:"blur(0px)",duration:{XF+0.08},ease:"expo.out"}},{c:.3f});')
        tl.append(f'tl.to("#{pv}",{{rotation:12,scale:1.4,filter:"blur(16px)",duration:{XF},ease:"power3.in"}},{c-0.1:.3f});')
    elif x == "zoomthru":
        tl.append(f'tl.to("#{pv}",{{scale:2.6,opacity:0,filter:"blur(14px)",duration:{XF},ease:"power3.in"}},{c-0.12:.3f});')
        tl.append(f'tl.fromTo("#{vid}",{{scale:.72,filter:"blur(12px)"}},{{scale:1.08,filter:"blur(0px)",duration:{XF+0.1},ease:"expo.out"}},{c:.3f});')
    elif x == "zoom":
        tl.append(f'tl.fromTo("#{vid}",{{opacity:0,scale:1.4,filter:"blur(18px)"}},{{opacity:1,scale:1.08,filter:"blur(0px)",duration:{XF},ease:"expo.out"}},{c:.3f});')
    elif x == "whip":
        tl.append(f'tl.fromTo("#{vid}",{{x:1100,filter:"blur(28px)"}},{{x:0,filter:"blur(0px)",duration:{XF},ease:"expo.out"}},{c:.3f});')
        tl.append(f'tl.to("#{pv}",{{x:-900,filter:"blur(28px)",duration:{XF},ease:"expo.out"}},{c:.3f});')
    elif x == "whipv":
        tl.append(f'tl.fromTo("#{vid}",{{y:1950,filter:"blur(28px)"}},{{y:0,filter:"blur(0px)",duration:{XF},ease:"expo.out"}},{c:.3f});')
        tl.append(f'tl.to("#{pv}",{{y:-1400,filter:"blur(28px)",duration:{XF},ease:"expo.out"}},{c:.3f});')
    elif x == "iris":
        tl.append(f'tl.fromTo("#{vid}",{{clipPath:"circle(0% at 50% 45%)"}},{{clipPath:"circle(120% at 50% 45%)",duration:{XF+0.08},ease:"power3.inOut"}},{c-0.06:.3f});')
    elif x == "flash":
        fid = f'fl{i:02d}'
        els.append(f'<div class="clip flash" id="{fid}" data-start="{c-0.1:.3f}" data-duration="0.45" data-track-index="6"></div>')
        tl.append(f'tl.fromTo("#{fid}",{{opacity:0}},{{opacity:.95,duration:.1,ease:"power2.in"}},{c-0.1:.3f});')
        tl.append(f'tl.to("#{fid}",{{opacity:0,duration:.3,ease:"power2.out"}},{c:.3f});')
        tl.append(f'tl.fromTo("#{vid}",{{scale:1.25}},{{scale:1.08,duration:.4,ease:"expo.out"}},{c:.3f});')
    sfx(f"sx{i:02d}", "whoosh.wav", c - 0.2, 0.28, 0.5)

# ---- Dialog, sari kata karaoke, grafik ---------------------------------------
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

def impact(at, strength=1.0):
    impacts.append(at)
    sfx(f"bm{len(impacts):02d}", "boom.wav", at, round(0.55 * strength, 2), 0.9)

for sc in SCENES:
    s0, dur, A = sc["s0"], sc["dur"], sc["anchor"]
    groups = chunks(sc["words"])
    for gi, g in enumerate(groups):
        cid = f'{sc["id"]}c{gi}'
        a = g[0]["rs"]; b = min(g[-1]["re"] + 0.18, s0 + dur)
        if gi + 1 < len(groups): b = min(b, groups[gi + 1][0]["rs"])
        spans = "".join(f'<span class="w" id="{cid}w{j}">{html.escape(w["txt"].rstrip(",.").upper())}</span> ' for j, w in enumerate(g))
        els.append(f'<div class="clip cap" id="{cid}" data-start="{a:.3f}" data-duration="{max(b-a,0.1):.3f}" data-track-index="2">{spans}</div>')
        for j, w in enumerate(g):
            wid = f"#{cid}w{j}"
            tl.append(f'tl.fromTo("{wid}",{{opacity:0,scale:.4,y:24}},{{opacity:1,scale:1.12,y:0,color:"{GOLD}",duration:.14,ease:"back.out(3)"}},{w["rs"]:.3f});')
            nxt = g[j + 1]["rs"] if j + 1 < len(g) else b
            tl.append(f'tl.to("{wid}",{{scale:1,color:"#ffffff",duration:.12}},{max(nxt, w["rs"]+0.15):.3f});')
    if "title" in sc:
        an, (l1, l2) = sc["title"]; a = A(an); tid = sc["id"] + "t"
        en = A(sc["title_until"]) if "title_until" in sc else s0 + dur
        fs = min(112, int(860 / (0.8 * max(len(l1), len(l2)))))
        chars = "".join(f'<span class="ch">{"&nbsp;" if ch == " " else html.escape(ch)}</span>' for ch in l1)
        els.append(f'<div class="clip title" id="{tid}" data-start="{a:.3f}" data-duration="{en-a:.3f}" data-track-index="3">'
                   f'<div class="mask"><div class="l1" style="font-size:{fs}px">{chars}</div></div>'
                   f'<div class="mask"><div class="l2" style="font-size:{fs}px">{html.escape(l2)}</div></div><div class="rule"></div></div>')
        tl.append(f'tl.from("#{tid} .ch",{{yPercent:120,rotation:14,opacity:0,duration:.38,stagger:.028,ease:"back.out(2.2)"}},{a:.3f});')
        tl.append(f'tl.from("#{tid} .l2",{{yPercent:110,scale:1.25,duration:.45,ease:"expo.out",transformOrigin:"0% 100%"}},{a+0.18:.3f});')
        tl.append(f'tl.fromTo("#{tid} .l2",{{backgroundPosition:"-120% 0"}},{{backgroundPosition:"220% 0",duration:.9,ease:"power2.inOut"}},{a+0.4:.3f});')
        tl.append(f'tl.from("#{tid} .rule",{{scaleX:0,duration:.5,ease:"expo.out",transformOrigin:"0% 50%"}},{a+0.3:.3f});')
        tl.append(f'tl.to("#{tid}",{{opacity:0,y:-30,filter:"blur(10px)",duration:.2}},{en-0.2:.3f});')
        impact(a + 0.18)
    if "sublogo" in sc:
        a = A(sc["sublogo"]); sid = sc["id"] + "s"
        b = A(sc["title"][0]) if "title" in sc else s0 + dur
        els.append(f'<div class="clip glass sublogo" id="{sid}" data-start="{a:.3f}" data-duration="{b-a:.3f}" data-track-index="3">'
                   f'<span>dengan</span><img src="assets/lg_subscribe_white.png" alt="LG Subscribe"></div>')
        tl.append(f'tl.fromTo("#{sid}",{{clipPath:"inset(0% 100% 0% 0% round 60px)",scale:1.2}},{{clipPath:"inset(0% 0% 0% 0% round 60px)",scale:1,duration:.5,ease:"expo.out"}},{a:.3f});')
        tl.append(f'tl.to("#{sid}",{{opacity:0,y:-20,duration:.2}},{b-0.2:.3f});')
        sfx("sublogosx", "shine.wav", a + 0.1, 0.22)
    if "chip" in sc:
        an, txt = sc["chip"]; a = A(an); cid = sc["id"] + "k"
        els.append(f'<div class="clip glass chip" id="{cid}" data-start="{a:.3f}" data-duration="{s0+dur-a:.3f}" data-track-index="3">'
                   f'<i></i>{html.escape(txt)}</div>')
        tl.append(f'tl.fromTo("#{cid}",{{clipPath:"inset(0% 100% 0% 0% round 60px)",x:-40,scale:1.15}},{{clipPath:"inset(0% 0% 0% 0% round 60px)",x:0,scale:1,duration:.45,ease:"expo.out"}},{a:.3f});')
        tl.append(f'tl.from("#{cid} i",{{scale:0,duration:.3,ease:"back.out(3)"}},{a+0.15:.3f});')
        impact(a + 0.05, 0.8)
    if sc.get("endcard"):
        eid = sc["id"] + "e"
        els.append(f'<div class="clip endcard" id="{eid}" data-start="{s0:.3f}" data-duration="{dur:.3f}" data-track-index="4">'
                   f'<div class="ec-k">PM</div><div class="ec-n"><span>NAJAA</span></div><div class="ec-r"></div>'
                   f'<div class="ec-s">Survey ikut bajet rumah korang</div></div>')
        tl.append(f'tl.from("#{eid}",{{opacity:0,duration:.25}},{s0:.3f});')
        tl.append(f'tl.from("#{eid} .ec-k",{{y:30,opacity:0,scaleX:1.6,duration:.5,ease:"expo.out"}},{s0+0.1:.3f});')
        tl.append(f'tl.from("#{eid} .ec-n span",{{yPercent:110,scale:1.3,duration:.55,ease:"expo.out"}},{s0+0.18:.3f});')
        tl.append(f'tl.fromTo("#{eid} .ec-n span",{{backgroundPosition:"-120% 0"}},{{backgroundPosition:"220% 0",duration:1.1,ease:"power2.inOut"}},{s0+0.6:.3f});')
        tl.append(f'tl.from("#{eid} .ec-r",{{scaleX:0,duration:.6,ease:"expo.out"}},{s0+0.4:.3f});')
        tl.append(f'tl.from("#{eid} .ec-s",{{y:20,opacity:0,filter:"blur(8px)",duration:.4,ease:"power3.out"}},{s0+0.55:.3f});')
        impact(s0 + 0.2)
        sfx("ecsx", "shine.wav", s0 + 0.6, 0.25)
        lastv = f'v{len(shots)-1:02d}'
        tl.append(f'tl.fromTo("#{lastv}",{{y:0,scale:1.08}},{{y:160,scale:1.24,duration:.8,ease:"expo.inOut"}},{s0:.3f});')

# ---- Impact: gegaran kamera + kilatan emas ------------------------------------
for k, at in enumerate(sorted(set(round(x, 3) for x in impacts))):
    for j, (dx, dy) in enumerate([(14, -10), (-12, 8), (9, -6), (-6, 4), (3, -2), (0, 0)]):
        tl.append(f'tl.to("#stage",{{x:{dx},y:{dy},duration:.035,ease:"none"}},{at + j*0.035:.3f});')
    sid = f"st{k:02d}"
    els.append(f'<div class="clip streak" id="{sid}" data-start="{at:.3f}" data-duration="0.45" data-track-index="6"></div>')
    tl.append(f'tl.fromTo("#{sid}",{{xPercent:-120,opacity:.9}},{{xPercent:120,opacity:0,duration:.42,ease:"power2.out"}},{at:.3f});')

# ---- Lapisan tetap -------------------------------------------------------------
els.append(f'<div class="clip grade" id="grade" data-start="0" data-duration="{TOTAL:.3f}" data-track-index="1"></div>')
els.append(f'<div class="clip logo" id="logo" data-start="0" data-duration="{TOTAL:.3f}" data-track-index="8">'
           f'<div class="lw"><img src="assets/lg_subscribe_white.png" alt="LG Subscribe"><div class="sheen"></div></div></div>')
tl.append('tl.fromTo("#logo .lw",{clipPath:"inset(0% 100% 0% 0%)",opacity:0},{clipPath:"inset(0% 0% 0% 0%)",opacity:1,duration:.7,ease:"expo.out"},0.05);')
sfx("logosx", "shine.wav", 0.2, 0.18)
s08 = next(s for s in SCENES if s["id"] == "s09"); s09 = next(s for s in SCENES if s["id"] == "s10"); s10 = SCENES[-1]
for at in [0.4, s08["anchor"]("w:dengan") + 0.2, s09["anchor"]("w:pm") + 0.2, s10["s0"] + 0.5]:
    tl.append(f'tl.fromTo("#logo .sheen",{{xPercent:-120}},{{xPercent:120,duration:.8,ease:"power2.inOut"}},{at:.3f});')
tl.append(f'tl.to("#logo",{{y:210,scale:1.6,duration:.6,ease:"expo.inOut"}},{s10["s0"]:.3f});')

json.dump([dict(id=i, name=n, start=round(s, 3), dur=d) for i, n, s, d in marks], open("scenes.json", "w"), indent=1, ensure_ascii=False)
json.dump([dict(t=round(c, 3), type=x) for c, x in cuts], open("cuts.json", "w"), indent=1)

vids = [e for e in els if e.startswith("<video")]; rest = [e for e in els if not e.startswith("<video")]
page = f"""<!doctype html>
<html><head><meta charset="utf-8">
<style>
  @font-face {{ font-family:"NJ Display"; src:url("assets/fonts/InterDisplay-Bold.otf"); font-weight:700; }}
  @font-face {{ font-family:"NJ Display"; src:url("assets/fonts/InterDisplay-ExtraBold.otf"); font-weight:800; }}
  @font-face {{ font-family:"NJ Display"; src:url("assets/fonts/InterDisplay-Black.otf"); font-weight:900; }}
  :root {{ --gold:{GOLD}; --gold2:#B8893E; }}
  html,body {{ margin:0; background:#000; }}
  #root {{ position:relative; width:1080px; height:1920px; overflow:hidden; background:#000; font-family:"NJ Display",sans-serif; }}
  #stage {{ position:absolute; inset:-40px; }}
  .clip {{ position:absolute; }}
  .shot {{ left:40px; top:40px; width:1080px; height:1920px; object-fit:cover; transform-origin:50% 45%; }}
  .grade {{ inset:0; z-index:50; pointer-events:none;
           background:
             linear-gradient(180deg,rgba(0,0,0,.62) 0%,rgba(0,0,0,.25) 22%,rgba(0,0,0,0) 34%,rgba(0,0,0,0) 58%,rgba(0,0,0,.55) 82%,rgba(0,0,0,.7) 100%),
             radial-gradient(ellipse 85% 70% at 50% 48%,rgba(0,0,0,0) 55%,rgba(0,0,0,.45) 100%),
             linear-gradient(0deg,rgba(255,190,110,.05),rgba(255,190,110,.05)); }}
  .flash {{ inset:0; z-index:60; background:radial-gradient(ellipse at 50% 45%,#fff 0%,#FFF2D6 55%,#F3D9A4 100%); opacity:0; }}
  .streak {{ left:-200px; top:-200px; width:1480px; height:2320px; z-index:61; pointer-events:none; mix-blend-mode:screen;
            background:linear-gradient(115deg,rgba(0,0,0,0) 40%,rgba(255,226,160,.55) 48%,rgba(255,250,235,.9) 50%,rgba(255,226,160,.55) 52%,rgba(0,0,0,0) 60%); }}
  .logo {{ left:0; right:0; top:190px; height:66px; z-index:80; display:flex; justify-content:center; transform-origin:50% 50%; }}
  .logo .lw {{ position:relative; height:58px; overflow:hidden; }}
  .logo img {{ height:58px; display:block; filter:drop-shadow(0 4px 14px rgba(0,0,0,.55)); }}
  .logo .sheen {{ position:absolute; inset:0;
                 background:linear-gradient(100deg,rgba(255,255,255,0) 35%,rgba(255,236,190,1) 50%,rgba(255,255,255,0) 65%);
                 -webkit-mask:url(assets/lg_subscribe_white.png) center/100% 100% no-repeat;
                 mask:url(assets/lg_subscribe_white.png) center/100% 100% no-repeat; }}
  .cap {{ left:70px; right:130px; top:1290px; text-align:center; font-weight:900; font-size:74px;
          line-height:1.12; color:#fff; z-index:70;
          -webkit-text-stroke:9px rgba(0,0,0,.9); paint-order:stroke fill; text-shadow:0 8px 24px rgba(0,0,0,.55); }}
  .cap .w {{ display:inline-block; margin:0 8px; }}
  .title {{ left:70px; right:130px; top:320px; z-index:70; }}
  .title .mask {{ overflow:hidden; padding:6px 0 10px; }}
  .title .l1, .title .l2 {{ font-weight:900; line-height:.98; letter-spacing:-2px; white-space:nowrap; }}
  .title .l1 {{ color:#fff; text-shadow:0 6px 30px rgba(0,0,0,.5); }}
  .title .ch {{ display:inline-block; }}
  .title .l2 {{ display:inline-block; background:linear-gradient(100deg,var(--gold2) 0%,var(--gold) 35%,#FFF6DD 50%,var(--gold) 65%,var(--gold2) 100%);
               background-size:200% 100%; background-position:-120% 0; -webkit-background-clip:text; background-clip:text; color:transparent;
               filter:drop-shadow(0 6px 22px rgba(0,0,0,.55)); }}
  .title .rule {{ width:200px; height:7px; margin-top:14px; background:linear-gradient(90deg,var(--gold),rgba(233,201,135,0)); }}
  .glass {{ background:rgba(12,12,14,.52); backdrop-filter:blur(16px) saturate(1.3); -webkit-backdrop-filter:blur(16px) saturate(1.3);
           border:2px solid rgba(233,201,135,.8); border-radius:60px; box-shadow:0 12px 40px rgba(0,0,0,.35); z-index:70; }}
  .chip {{ left:70px; top:330px; color:#fff; font-weight:900; font-size:58px; letter-spacing:3px;
          padding:18px 38px 20px 30px; display:flex; align-items:center; gap:20px; white-space:nowrap; transform-origin:0% 50%; }}
  .chip i {{ width:20px; height:20px; border-radius:50%; background:var(--gold); box-shadow:0 0 18px var(--gold); }}
  .sublogo {{ left:70px; top:330px; color:#fff; font-weight:700; font-size:44px; padding:16px 34px; display:flex; align-items:center; gap:18px; transform-origin:0% 50%; }}
  .sublogo img {{ height:42px; }}
  .endcard {{ inset:0; z-index:75; display:flex; flex-direction:column; align-items:center; padding-top:540px;
             background:linear-gradient(180deg,rgba(0,0,0,.85) 0%,rgba(0,0,0,.72) 38%,rgba(0,0,0,.1) 60%,rgba(0,0,0,0) 100%); color:#fff; }}
  .ec-k {{ font-size:56px; font-weight:800; letter-spacing:22px; margin-left:22px; }}
  .ec-n {{ overflow:hidden; padding:0 10px 10px; }}
  .ec-n span {{ display:block; font-size:230px; font-weight:900; line-height:.95; letter-spacing:-6px;
               background:linear-gradient(100deg,var(--gold2) 0%,var(--gold) 35%,#FFF6DD 50%,var(--gold) 65%,var(--gold2) 100%);
               background-size:200% 100%; -webkit-background-clip:text; background-clip:text; color:transparent; }}
  .ec-r {{ width:420px; height:4px; background:linear-gradient(90deg,rgba(233,201,135,0),var(--gold),rgba(233,201,135,0)); margin:18px 0 26px; }}
  .ec-s {{ font-size:50px; font-weight:700; letter-spacing:1px; }}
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
print(f"index.html v3: {len(shots)} shot, {len(cuts)} potongan, {len(impacts)} impact, durasi {TOTAL:.2f} s")
for i, n, s, d in marks:
    print(f"  {i:5s} {s:6.2f}–{s+d:6.2f}  {n}")
