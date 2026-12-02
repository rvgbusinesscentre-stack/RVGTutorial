"""Video ALL FRIDGE PRODUCT — versi MINIMAL x CALLOUT. v2: checklist ganti telefon chat."""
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

FIX = {
    ("v5n", "Desain"): "Design",  # pembetulan ejaan yang disahkan pengguna (2026-11-29)
    ("9526", "KLG"): "LG", ("9544", "kuahkan"): "keluarkan", ("9545", "The"): "dengan",
    ("9545", "KLG"): "LG", ("9545", "Subscribed"): "Subscribe", ("9547", "Najas"): "Najaa",
    ("intro", "Ejap"): "Eh jap", ("v9", "survei"): "survey",   # ejaan sari kata pilihan pengguna
}
GOLD = "#E9C987"
PRE, POST = 0.04, 0.06   # nafas yang dikekalkan sebelum/selepas ucapan
TAIL = 0.35       # shot keluar dipanjangkan untuk crossfade
XF = 0.35         # durasi crossfade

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
    dict(id="s05", name="French Door (IMG_9652, ganti v4)", dlg=("u_v4n", "v4n", 0.0, 3.1), vis=[(0, "sync")],
         chip=("w:french", "FRENCH DOOR"), tail=1.35),   # ekor tunjuk semua pintu terbuka
    dict(id="s06", name="Design premium (v5)", dlg=("u_v5", "v5", 0.0, 3.45), vis=[(0, "sync")],
         chip=("w:design", "DESIGN PREMIUM"), tail=0.05, keep_pauses=True),
    dict(id="s07", name="Ruang simpanan (IMG_9651, ganti v5_s + v5ss)", dlg=("u_v5n", "v5n", 0.0, 6.69), vis=[(0, "sync")],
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


# ================= Konfigurasi FX: peti ais (gaya callout) =================
def AUDIO_SRC(f): return f
ENDLINE = "Survey ikut bajet rumah korang"
HL = {"baru", "macam-macam", "model", "dua", "pintu", "side", "french", "door", "premium", "eksklusif", "keluarga",
      "mudah", "ribuan", "sekaligus", "ansuran", "subscribe", "najaa", "bajet", "rosak"}
FX = {
    "s01": [dict(k="emoji", at="w:korang", e="👀", pos=(780, 470), size=150),
            dict(k="emoji", at="w:janganlah", e="✋", pos=(800, 760), size=150)],
    "s02": [dict(k="cards", at="w:macam-macam", y=400, items=[("fridge2", "2 Pintu"), ("sbs", "Side by Side"), ("french", "French Door")], size=240, stagger=.15)],
    "s03": [dict(k="callout", at="w:dua", txt="2 PINTU", box=(80, 400), to=(800, 780))],
    "s04": [dict(k="callout", at="w:side", txt="SIDE BY SIDE", box=(80, 400), to=(920, 900))],
    "s05": [dict(k="callout", at="w:french", txt="FRENCH DOOR", box=(80, 380), to=(720, 860)),
            dict(k="emoji", at=1.8, e="✨", pos=(860, 560), size=130)],
    "s06": [dict(k="headline", at="w:design", y=360, lines=("Design lebih", "PREMIUM ✨")),
            dict(k="emoji", at="w:semua", e="👍", pos=(820, 780), size=140)],
    "s07": [dict(k="headline", at="w:design", until="w:ruang", y=380, lines=("Nampak", "EKSKLUSIF ✨")),
            dict(k="callout", at="w:keperluan", txt="IKUT KEPERLUAN KELUARGA", box=(70, 380), to=(540, 1000)),
            dict(k="emoji", at="w:barang", e="🛒", pos=(800, 1150), size=140, move="bounce")],
    "s08": [dict(k="vs", at="w:keluarkan", y=420, no="Bayar ribuan sekaligus")],
    "s09": [dict(k="vs", at=0, y=420, no="Bayar ribuan sekaligus", no_in=False, yes="Ansuran bulanan 💰", yes_at="w:ansuran", sfx=False),
            dict(k="logopulse", at="w:subscribe", sfx=False)],
    "s10": [dict(k="checklist", at="w:berapa", until=("s11", "w:jangan"), y=430,
                 rows=[("Tanya bayaran bulanan", "w:berapa"), ("PM Najaa sekarang", "w:pm"), ("Survey ikut bajet", ("s11", "w:bajet"))])],
    "s11": [dict(k="headline", at="w:jangan", y=380, lines=("Jangan tunggu", "ROSAK ⚠️"))],
}

# ================= Bahagian visual: CALLOUT (gaya rujukan TikTok pengguna) =================
# Caption putih tebal ditaip, keyword kuning, kotak callout kuning + anak panah melengkung,
# kad ikon, kad ❌/✅, emoji, mockup telefon. Konfigurasi per projek dalam _fx.py (FX, HL, ...).
import math
YEL = "#FFFFFF"; RED = "#A50034"
els, tl, cuts = [], [], []
SC = {sc["id"]: sc for sc in SCENES}

def wt(w): return w.get("txt", w.get("w", ""))
def sfx(id_, f, at, vol, d=0.6):
    els.append(f'<audio class="clip" id="{id_}" src="assets/{f}" data-start="{max(at,0):.3f}" data-duration="{d}" data-volume="{vol}" data-track-index="7"></audio>')
def T(sid, an):
    if isinstance(an, tuple): sid, an = an
    sc = SC[sid]
    if an == "end": return sc["s0"] + sc["dur"]
    return max(sc["s0"], sc["anchor"](an))

ICON = {  # ikon garis putih, viewBox 0 0 100 100
    "fridge2": '<rect x="26" y="6" width="48" height="88" rx="6"/><line x1="26" y1="36" x2="74" y2="36"/><line x1="66" y1="16" x2="66" y2="28"/><line x1="66" y1="44" x2="66" y2="62"/>',
    "sbs": '<rect x="18" y="6" width="64" height="88" rx="6"/><line x1="50" y1="6" x2="50" y2="94"/><line x1="44" y1="38" x2="44" y2="58"/><line x1="56" y1="38" x2="56" y2="58"/>',
    "french": '<rect x="18" y="6" width="64" height="88" rx="6"/><line x1="50" y1="6" x2="50" y2="56"/><line x1="18" y1="56" x2="82" y2="56"/><line x1="50" y1="56" x2="50" y2="94"/><line x1="44" y1="24" x2="44" y2="40"/><line x1="56" y1="24" x2="56" y2="40"/>',
    "washer": '<rect x="14" y="8" width="72" height="84" rx="8"/><line x1="14" y1="26" x2="86" y2="26"/><circle cx="50" cy="58" r="22"/><circle cx="50" cy="58" r="12"/><circle cx="26" cy="17" r="2.5"/><circle cx="36" cy="17" r="2.5"/>',
    "dryer": '<rect x="14" y="8" width="72" height="84" rx="8"/><line x1="14" y1="26" x2="86" y2="26"/><circle cx="50" cy="58" r="22"/><path d="M38 52 q6 -6 12 0 t12 0 M38 62 q6 -6 12 0 t12 0"/><circle cx="26" cy="17" r="2.5"/>',
    "topload": '<rect x="16" y="26" width="68" height="66" rx="6"/><path d="M16 26 L24 10 L76 10 L84 26"/><ellipse cx="50" cy="18" rx="18" ry="4"/><line x1="16" y1="40" x2="84" y2="40"/><circle cx="72" cy="33" r="2.5"/>',
    "twoin1": '<rect x="14" y="8" width="72" height="84" rx="8"/><line x1="14" y1="26" x2="86" y2="26"/><circle cx="50" cy="58" r="22"/><circle cx="50" cy="58" r="12"/><circle cx="72" cy="17" r="4"/><path d="M72 9v-3M72 28v-3M80 17h3M61 17h3"/>',
    "tower": '<rect x="28" y="3" width="44" height="94" rx="6"/><circle cx="50" cy="25" r="13"/><rect x="34" y="45" width="32" height="8" rx="2"/><circle cx="50" cy="75" r="13"/>',
}
def icon(k): return f'<svg viewBox="0 0 100 100" class="ic"><g fill="none" stroke="#fff" stroke-width="5" stroke-linecap="round" stroke-linejoin="round">{ICON[k]}</g></svg>'

# ---- Shot + transition: punch zoom + kilat putih di sempadan scene
scene_starts = {sc["s0"] for sc in SCENES[1:]}
for i, sh in enumerate(shots):
    last = i == len(shots) - 1
    d = sh["d"] + (0 if last else TAIL)
    vid = f"v{i:02d}"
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
        sfx(f"sx{i:02d}", "swish.wav", c - 0.15, 0.12, 0.6)
        cuts.append((c, "wipe"))
    else:
        tl.append(f'tl.fromTo("#{vid}",{{opacity:0}},{{opacity:1,duration:.15,ease:"none"}},{c:.3f});')
        cuts.append((c, "cut"))

for au in audios:
    els.append(f'<audio class="clip" id="{au["id"]}" src="assets/{AUDIO_SRC(au["f"])}" data-start="{au["st"]:.3f}" data-duration="{au["d"]:.3f}" '
               f'data-media-start="{au["ms"]:.3f}" data-volume="1" data-track-index="5"></audio>')

# ---- Caption ditaip (huruf demi huruf), keyword kuning
def chunks(words, maxw=3):
    out, cur = [], []
    for w in words:
        cur.append(w)
        if len(cur) >= maxw or wt(w)[-1:] in ",.?!": out.append(cur); cur = []
    if cur: out.append(cur)
    return out
for sc in SCENES:
    if not sc["words"]: continue
    end = sc["s0"] + sc["dur"]; groups = chunks(sc["words"])
    for gi, g in enumerate(groups):
        cid = f'{sc["id"]}c{gi}'
        a = g[0]["rs"]; b = min(g[-1]["re"] + 0.25, end)
        if gi + 1 < len(groups): b = min(b, groups[gi + 1][0]["rs"])
        spans = []
        for j, w in enumerate(g):
            txt = wt(w).rstrip(",.")
            hl = " hl" if txt.lower().rstrip("?!") in HL else ""
            chars = "".join(f'<i>{html.escape(ch)}</i>' for ch in txt)
            spans.append(f'<span class="w{hl}" id="{cid}w{j}">{chars}</span>')
        els.append(f'<div class="clip cap" id="{cid}" data-start="{a:.3f}" data-duration="{max(b-a,0.1):.3f}" data-track-index="2">{" ".join(spans)}</div>')
        for j, w in enumerate(g):
            n = max(len(wt(w)), 1); st = min(0.03, max(0.012, (w["re"] - w["rs"]) * 0.8 / n))
            tl.append(f'tl.fromTo("#{cid}w{j} i",{{opacity:0}},{{opacity:1,duration:.01,stagger:{st:.3f}}},{w["rs"]:.3f});')
            if " hl" in spans[j]:
                tl.append(f'tl.fromTo("#{cid}w{j}",{{backgroundSize:"0% 8px"}},{{backgroundSize:"100% 8px",duration:.25,ease:"power2.out"}},{w["rs"]:.3f});')

# ---- Elemen FX
def arrow_path(sx, sy, tx, ty):
    cx, cy = (sx + (tx - sx) * 0.1, ty - (ty - sy) * 0.15) if abs(tx - sx) > 120 else (sx + 160 * (1 if tx < 540 else -1), (sy + ty) / 2)
    # anak panah: arah di hujung = (t - c)
    dx, dy = tx - cx, ty - cy; L = math.hypot(dx, dy) or 1; ux, uy = dx / L, dy / L
    hx1, hy1 = tx - 34 * ux + 22 * uy, ty - 34 * uy - 22 * ux
    hx2, hy2 = tx - 34 * ux - 22 * uy, ty - 34 * uy + 22 * ux
    pts = [((1 - t) ** 2 * sx + 2 * (1 - t) * t * cx + t * t * tx, (1 - t) ** 2 * sy + 2 * (1 - t) * t * cy + t * t * ty) for t in [k / 40 for k in range(41)]]
    ln = sum(math.hypot(b[0] - a[0], b[1] - a[1]) for a, b in zip(pts, pts[1:]))
    return f"M{sx:.0f} {sy:.0f} Q{cx:.0f} {cy:.0f} {tx:.0f} {ty:.0f}", f"M{hx1:.0f} {hy1:.0f} L{tx:.0f} {ty:.0f} L{hx2:.0f} {hy2:.0f}", ln

for sc in SCENES:
    for k, fx in enumerate(FX.get(sc["id"], [])):
        kind, an = fx["k"], fx["at"]
        a = T(sc["id"], an); b = T(sc["id"], fx["until"]) if "until" in fx else sc["s0"] + sc["dur"]
        eid = f'{sc["id"]}f{k}'; d = b - a
        def out(sel=f"#{eid}", b=b): tl.append(f'tl.to("{sel}",{{opacity:0,duration:.2}},{b-0.2:.3f});')
        if fx.get("sfx", True): sfx(eid + "p", "pop.wav", a, 0.22, 0.5)
        if kind == "callout":
            x, y = fx["box"]; tx, ty = fx["to"]; txt = fx["txt"]
            bw = min(len(txt) * 33 + 76, 940); bh = 96
            sx = x + bw * (0.7 if tx > x + bw / 2 else 0.3); sy = y + bh + 10
            p, h, ln = arrow_path(sx, sy, tx, ty)
            els.append(f'<div class="clip co" id="{eid}" data-start="{a:.3f}" data-duration="{d:.3f}" data-track-index="3">'
                       f'<svg class="arw" viewBox="0 0 1080 1920"><path class="ap" d="{p}" style="stroke-dasharray:{ln:.0f};stroke-dashoffset:{ln:.0f}"/><path class="ah" d="{h}"/>'
                       f'<circle class="ring" cx="{tx}" cy="{ty}" r="46"/></svg>'
                       f'<div class="box" style="left:{x}px;top:{y}px">{html.escape(txt)}</div></div>')
            tl.append(f'tl.fromTo("#{eid} .box",{{clipPath:"inset(0% 100% 0% 0%)"}},{{clipPath:"inset(0% 0% 0% 0%)",duration:.45,ease:"power3.inOut"}},{a:.3f});')
            tl.append(f'tl.to("#{eid} .ap",{{strokeDashoffset:0,duration:.4,ease:"power2.inOut"}},{a+0.2:.3f});')
            tl.append(f'tl.fromTo("#{eid} .ah",{{opacity:0}},{{opacity:1,duration:.1}},{a+0.55:.3f});')
            tl.append(f'tl.fromTo("#{eid} .ring",{{opacity:0,scale:.4,transformOrigin:"50% 50%"}},{{opacity:1,scale:1,duration:.3,ease:"back.out(2)"}},{a+0.55:.3f});')
            n = max(int((d - 1.2) / 0.7), 0)
            if n: tl.append(f'tl.to("#{eid} .ring",{{scale:1.25,opacity:.5,duration:.35,yoyo:true,repeat:{n*2-1},ease:"sine.inOut"}},{a+0.9:.3f});')
            out()
        elif kind == "cards":
            items = fx["items"]; plus = fx.get("plus", False); y = fx.get("y", 400); sz = fx.get("size", 200)
            parts = []
            for j, (ic, lbl) in enumerate(items):
                if plus and j: parts.append('<div class="plus">+</div>')
                num = f'<b>{j+1:02d}</b>' if fx.get("num") else ""
                parts.append(f'<div class="card" style="width:{sz}px">{num}<div class="ib" style="height:{sz}px">{icon(ic)}</div><div class="cl">{html.escape(lbl)}</div></div>')
            els.append(f'<div class="clip cards" id="{eid}" style="top:{y}px" data-start="{a:.3f}" data-duration="{d:.3f}" data-track-index="3">{"".join(parts)}</div>')
            tl.append(f'tl.fromTo("#{eid} .card, #{eid} .plus",{{scale:0,y:40}},{{scale:1,y:0,duration:.35,stagger:{fx.get("stagger", .12)},ease:"back.out(2)"}},{a:.3f});')
            for hi, hat in fx.get("hl", []):
                ht = T(sc["id"], hat)
                tl.append(f'tl.to("#{eid} .card:nth-of-type({hi+1}) .ib",{{backgroundColor:"{RED}",duration:.15}},{ht:.3f});')
                tl.append(f'tl.fromTo("#{eid} .card:nth-of-type({hi+1})",{{scale:1.18}},{{scale:1,duration:.3,ease:"back.out(3)"}},{ht:.3f});')
            out()
        elif kind == "vs":
            y = fx.get("y", 400)
            yes = f'<div class="row yes"><span class="mk">✅</span><span class="t">{html.escape(fx["yes"])}</span></div>' if fx.get("yes") else ""
            els.append(f'<div class="clip vs" id="{eid}" style="top:{y}px" data-start="{a:.3f}" data-duration="{d:.3f}" data-track-index="3">'
                       f'<div class="row no"><span class="mk">❌</span><span class="t">{html.escape(fx["no"])}</span></div>{yes}</div>')
            if fx.get("no_in", True):
                tl.append(f'tl.fromTo("#{eid} .no",{{x:-80,opacity:0}},{{x:0,opacity:1,duration:.35,ease:"back.out(2)"}},{a:.3f});')
                tl.append(f'tl.fromTo("#{eid} .no .mk",{{scale:2.2}},{{scale:1,duration:.3,ease:"back.out(3)"}},{a+0.15:.3f});')
            if fx.get("yes"):
                ya = T(sc["id"], fx["yes_at"]) if "yes_at" in fx else a + 0.5
                tl.append(f'tl.to("#{eid} .no",{{opacity:.55,scale:.9,duration:.25}},{ya:.3f});')
                tl.append(f'tl.fromTo("#{eid} .yes",{{x:80,opacity:0}},{{x:0,opacity:1,duration:.35,ease:"back.out(2)"}},{ya:.3f});')
                tl.append(f'tl.fromTo("#{eid} .yes .mk",{{scale:2.4,rotation:-20}},{{scale:1,rotation:0,duration:.35,ease:"back.out(3)"}},{ya+0.1:.3f});')
                sfx(eid + "q", "pop.wav", ya, 0.24, 0.5)
            out()
        elif kind == "emoji":
            x, y = fx["pos"]; sz = fx.get("size", 140)
            els.append(f'<div class="clip emo" id="{eid}" style="left:{x}px;top:{y}px;font-size:{sz}px" data-start="{a:.3f}" data-duration="{d:.3f}" data-track-index="3">{fx["e"]}</div>')
            tl.append(f'tl.fromTo("#{eid}",{{scale:0,rotation:-25}},{{scale:1,rotation:0,duration:.4,ease:"back.out(2.5)"}},{a:.3f});')
            mv = fx.get("move", "float")
            n = max(int((d - 0.6) / 0.5), 0)
            if n and mv == "bounce": tl.append(f'tl.to("#{eid}",{{y:28,duration:.25,yoyo:true,repeat:{n*2-1},ease:"sine.inOut"}},{a+0.4:.3f});')
            elif n: tl.append(f'tl.to("#{eid}",{{y:-14,rotation:6,duration:.5,yoyo:true,repeat:{n-1},ease:"sine.inOut"}},{a+0.4:.3f});')
            out()
        elif kind == "headline":
            y = fx.get("y", 400); l1, l2 = fx["lines"]
            els.append(f'<div class="clip hd" id="{eid}" style="top:{y}px" data-start="{a:.3f}" data-duration="{d:.3f}" data-track-index="3">'
                       f'<div class="h1">{html.escape(l1)}</div><div class="h2">{html.escape(l2)}</div></div>')
            tl.append(f'tl.fromTo("#{eid} .h1",{{y:30,opacity:0}},{{y:0,opacity:1,duration:.3,ease:"power3.out"}},{a:.3f});')
            tl.append(f'tl.fromTo("#{eid} .h2",{{y:40,opacity:0}},{{y:0,opacity:1,duration:.45,ease:"power3.out"}},{a+0.15:.3f});')
            out()
        elif kind == "img":
            y = fx.get("y", 380)
            els.append(f'<div class="clip ill" id="{eid}" style="top:{y}px" data-start="{a:.3f}" data-duration="{d:.3f}" data-track-index="4">'
                       f'<img class="{fx.get("cls","")}" src="assets/{fx["src"]}" alt="{html.escape(fx["lbl"])}"><div class="lb">{html.escape(fx["lbl"])}</div><div class="nt">ilustrasi susunan</div></div>')
            tl.append(f'tl.fromTo("#{eid}",{{scale:.6,opacity:0,rotation:-4}},{{scale:1,opacity:1,rotation:0,duration:.4,ease:"back.out(1.8)"}},{a:.3f});')
            tl.append(f'tl.fromTo("#{eid} .lb",{{scale:0}},{{scale:1,duration:.3,ease:"back.out(3)"}},{a+0.25:.3f});')
            out()
        elif kind == "phone":
            q, r = fx["msgs"]
            els.append(f'<div class="clip phone" id="{eid}" style="left:{fx.get("left", 600)}px" data-start="{a:.3f}" data-duration="{d:.3f}" data-track-index="4">'
                       f'<div class="scr"><div class="top"><div class="av">N</div><div><div class="nm">Najaa</div><div class="on">online</div></div></div>'
                       f'<div class="bb q">{html.escape(q)}</div><div class="bb r">{html.escape(r)}</div></div></div>')
            sgn = -1 if fx.get("left", 600) < 400 else 1
            tl.append(f'tl.fromTo("#{eid}",{{x:{520*sgn},rotation:{14*sgn}}},{{x:0,rotation:{-5*sgn},duration:.5,ease:"back.out(1.5)"}},{a:.3f});')
            tl.append(f'tl.fromTo("#{eid} .q",{{scale:0,transformOrigin:"0% 100%"}},{{scale:1,duration:.3,ease:"back.out(2.5)"}},{a+0.5:.3f});')
            tl.append(f'tl.fromTo("#{eid} .r",{{scale:0,transformOrigin:"100% 100%"}},{{scale:1,duration:.3,ease:"back.out(2.5)"}},{a+1.1:.3f});')
            sfx(eid + "q", "pop.wav", a + 1.1, 0.22, 0.5)
            out()
        elif kind == "button":
            ta = T(sc["id"], fx["tap"])
            els.append(f'<div class="clip btn" id="{eid}" data-start="{a:.3f}" data-duration="{d:.3f}" data-track-index="4">'
                       f'<div class="pill">{html.escape(fx["txt"])}</div><div class="rip"></div><div class="hand">👆</div></div>')
            tl.append(f'tl.fromTo("#{eid} .pill",{{y:60,opacity:0}},{{y:0,opacity:1,duration:.45,ease:"back.out(1.8)"}},{a:.3f});')
            tl.append(f'tl.fromTo("#{eid} .hand",{{y:260,opacity:0}},{{y:0,opacity:1,duration:.4,ease:"power3.out"}},{ta-0.4:.3f});')
            tl.append(f'tl.to("#{eid} .pill",{{scale:.9,duration:.08}},{ta:.3f});')
            tl.append(f'tl.to("#{eid} .pill",{{scale:1,duration:.3,ease:"back.out(3)"}},{ta+0.08:.3f});')
            tl.append(f'tl.to("#{eid} .hand",{{y:14,duration:.08,yoyo:true,repeat:1}},{ta-0.02:.3f});')
            tl.append(f'tl.fromTo("#{eid} .rip",{{scale:.3,opacity:.8}},{{scale:2.4,opacity:0,duration:.6,ease:"power2.out",immediateRender:false}},{ta:.3f});')
            sfx(eid + "t", "pop.wav", ta, 0.25, 0.5)
            out()
        elif kind == "checklist":
            rows = "".join(f'<div class="row" id="{eid}r{j}"><span class="bx"><i>✔</i></span><span class="t">{html.escape(t_)}</span></div>' for j, (t_, _) in enumerate(fx["rows"]))
            els.append(f'<div class="clip chk" id="{eid}" style="top:{fx.get("y", 420)}px" data-start="{a:.3f}" data-duration="{d:.3f}" data-track-index="4">{rows}</div>')
            tl.append(f'tl.fromTo("#{eid}",{{clipPath:"inset(0% 100% 0% 0%)"}},{{clipPath:"inset(0% 0% 0% 0%)",duration:.45,ease:"power3.inOut"}},{a:.3f});')
            tl.append(f'tl.fromTo("#{eid} .row",{{x:-30,opacity:0}},{{x:0,opacity:.55,duration:.35,stagger:.1,ease:"power3.out"}},{a+0.2:.3f});')
            for j, (_, ran) in enumerate(fx["rows"]):
                rt = max(T(sc["id"], ran), a + 0.5 + 0.1 * j)
                tl.append(f'tl.to("#{eid}r{j}",{{opacity:1,duration:.15}},{rt:.3f});')
                tl.append(f'tl.to("#{eid}r{j} .bx",{{backgroundColor:"{RED}",borderColor:"{RED}",duration:.15}},{rt:.3f});')
                tl.append(f'tl.fromTo("#{eid}r{j} .bx i",{{scale:0}},{{scale:1,duration:.3,ease:"back.out(3)"}},{rt:.3f});')
                if j: sfx(f"{eid}k{j}", "pop.wav", rt, 0.2, 0.5)
            out()
        elif kind == "logopulse":
            tl.append(f'tl.fromTo("#logo img",{{scale:1.35}},{{scale:1,duration:.45,ease:"back.out(3)"}},{a:.3f});')
    if sc.get("endcard"):
        s0, dur = sc["s0"], sc["dur"]; eid = sc["id"] + "e"
        els.append(f'<div class="clip endcard" id="{eid}" data-start="{s0:.3f}" data-duration="{dur:.3f}" data-track-index="4">'
                   f'<img src="assets/lg_subscribe_badge.png" alt="LG Subscribe"><div class="pm">PM 💬</div><div class="nm">NAJAA</div><div class="bar"></div><div class="ln">{html.escape(ENDLINE)}</div></div>')
        tl.append(f'tl.fromTo("#{eid}",{{opacity:0}},{{opacity:1,duration:.3}},{s0:.3f});')
        tl.append(f'tl.fromTo("#{eid} > *",{{y:24,opacity:0}},{{y:0,opacity:1,duration:.5,stagger:.08,ease:"power3.out"}},{s0+0.3:.3f});')
        tl.append(f'tl.to("#logo",{{opacity:0,duration:.2}},{s0:.3f});')
        sfx(eid + "p", "pop.wav", s0 + 0.2, 0.25, 0.5)

els.append(f'<div class="clip grade" id="grade" data-start="0" data-duration="{TOTAL:.3f}" data-track-index="1"></div>')
els.append(f'<div class="clip logo" id="logo" data-start="0" data-duration="{TOTAL:.3f}" data-track-index="8"><img src="assets/lg_subscribe_badge.png" alt="LG Subscribe"></div>')
tl.append('tl.fromTo("#logo img",{opacity:0,y:-10},{opacity:1,y:0,duration:.5,ease:"power2.out"},0.15);')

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
  @font-face {{ font-family:"NJ Emoji"; src:url("assets/fonts/NotoColorEmoji.ttf"); }}
  :root {{ --red:{RED}; }}
  html,body {{ margin:0; background:#111; }}
  #root {{ position:relative; width:1080px; height:1920px; overflow:hidden; background:#111; font-family:"NJ Min","NJ Emoji",sans-serif; }}
  #stage {{ position:absolute; inset:0; }}
  .clip {{ position:absolute; }}
  .shot {{ left:0; top:0; width:1080px; height:1920px; object-fit:cover; transform-origin:50% 50%; filter:saturate(.92) contrast(1.04) brightness(1.03); }}
  .grade {{ inset:0; z-index:50; pointer-events:none; background:linear-gradient(180deg,rgba(0,0,0,.30) 0%,rgba(0,0,0,0) 20%,rgba(0,0,0,0) 62%,rgba(0,0,0,.45) 100%); }}
  .wline {{ left:0; top:0; width:8px; height:1920px; background:var(--red); z-index:60; }}
  .logo {{ left:0; right:0; top:180px; z-index:80; display:flex; justify-content:center; }}
  .logo img {{ height:52px; }}
  .cap {{ left:80px; right:80px; top:1400px; z-index:70; text-align:center; font-weight:800; font-size:64px; line-height:1.2; color:#fff;
          text-shadow:0 2px 18px rgba(0,0,0,.6),0 0 2px rgba(0,0,0,.5); letter-spacing:-.5px; }}
  .cap .w {{ display:inline-block; padding-bottom:6px; }}
  .cap .w i {{ font-style:normal; }}
  .cap .hl {{ background:linear-gradient(var(--red),var(--red)) no-repeat 0 100%/0% 8px; }}
  .co {{ inset:0; z-index:72; pointer-events:none; }}
  .co .arw {{ position:absolute; inset:0; width:1080px; height:1920px; overflow:visible; }}
  .co .ap, .co .ah {{ fill:none; stroke:#fff; stroke-width:6; stroke-linecap:round; stroke-linejoin:round; filter:drop-shadow(0 2px 6px rgba(0,0,0,.5)); }}
  .co .ring {{ fill:rgba(165,0,52,.25); stroke:#fff; stroke-width:5; }}
  .co .box {{ position:absolute; background:rgba(18,18,22,.55); backdrop-filter:blur(22px) saturate(1.2); -webkit-backdrop-filter:blur(22px) saturate(1.2);
             border:1.5px solid rgba(255,255,255,.25); border-left:12px solid var(--red); color:#fff; font-weight:800; font-size:50px; line-height:1;
             padding:22px 34px 20px 30px; border-radius:6px; white-space:nowrap; letter-spacing:-.5px; }}
  .cards {{ left:0; right:0; z-index:72; display:flex; justify-content:center; align-items:center; gap:18px; }}
  .cards .card {{ position:relative; display:flex; flex-direction:column; align-items:center; gap:12px; }}
  .cards .ib {{ width:100%; border-radius:8px; background:rgba(18,18,22,.45); backdrop-filter:blur(22px); -webkit-backdrop-filter:blur(22px); border:1.5px solid rgba(255,255,255,.3);
               border-bottom:8px solid var(--red); display:flex; align-items:center; justify-content:center; }}
  .cards .ic {{ width:62%; height:62%; }}
  .cards .cl {{ color:#fff; font-weight:700; font-size:34px; text-align:center; line-height:1.05; text-shadow:0 2px 12px rgba(0,0,0,.6); }}
  .cards b {{ position:absolute; top:-16px; left:-10px; z-index:2; background:var(--red); color:#fff; font-weight:800; font-size:28px; padding:4px 12px; border-radius:4px; }}
  .cards .plus {{ color:#fff; font-weight:300; font-size:110px; line-height:1; margin-top:-40px; text-shadow:0 0 18px rgba(165,0,52,.9); }}
  .vs {{ left:60px; right:60px; z-index:72; display:flex; flex-direction:column; align-items:center; gap:16px; }}
  .vs .row {{ display:flex; align-items:center; gap:18px; padding:18px 34px 18px 24px; border-radius:6px; font-weight:800; font-size:54px; white-space:nowrap; letter-spacing:-.5px; }}
  .vs .no {{ background:rgba(18,18,22,.55); backdrop-filter:blur(22px); -webkit-backdrop-filter:blur(22px); color:rgba(255,255,255,.85); border:1.5px solid rgba(255,255,255,.25); }}
  .vs .no .t {{ text-decoration:line-through; text-decoration-color:var(--red); text-decoration-thickness:6px; }}
  .vs .yes {{ background:#fff; color:#111; border-left:12px solid var(--red); box-shadow:0 14px 34px rgba(0,0,0,.35); }}
  .vs .mk {{ font-size:56px; display:inline-block; }}
  .emo {{ z-index:73; line-height:1; filter:drop-shadow(0 6px 10px rgba(0,0,0,.35)); }}
  .hd {{ left:70px; right:70px; z-index:72; text-align:left; }}
  .hd .h1 {{ color:rgba(255,255,255,.9); font-weight:300; font-size:64px; letter-spacing:-1px; text-shadow:0 2px 16px rgba(0,0,0,.5); }}
  .hd .h2 {{ display:inline-block; margin-top:4px; color:#fff; font-weight:900; font-size:116px; line-height:1; letter-spacing:-3px; padding-bottom:10px;
            border-bottom:12px solid var(--red); text-shadow:0 2px 22px rgba(0,0,0,.45); }}
  .ill {{ left:90px; right:90px; height:860px; z-index:72; border-radius:8px; background:rgba(255,255,255,.94); overflow:hidden; }}
  .ill img {{ position:absolute; left:0; right:0; margin:0 auto; top:40px; height:640px; }}
  .ill img.side {{ height:auto; width:820px; top:120px; }}
  .ill .lb {{ position:absolute; left:0; right:0; margin:0 auto; width:max-content; bottom:46px; background:var(--red); color:#fff; font-weight:800; font-size:46px; padding:14px 34px; border-radius:4px; }}
  .ill .nt {{ position:absolute; right:24px; top:16px; font-weight:700; font-size:22px; color:rgba(0,0,0,.45); }}
  .btn {{ left:0; right:0; top:1590px; height:200px; z-index:75; display:flex; justify-content:center; }}
  .btn .pill {{ position:relative; z-index:2; background:#1E6BFF; color:#fff; font-weight:800; font-size:56px; padding:30px 70px; border-radius:999px; height:max-content;
               box-shadow:0 16px 40px rgba(30,107,255,.45),0 0 0 6px rgba(255,255,255,.35); letter-spacing:-.5px; }}
  .btn .rip {{ position:absolute; left:50%; top:60px; width:200px; height:200px; margin-left:-100px; margin-top:-100px; border-radius:50%; border:6px solid #fff; z-index:3; opacity:0; }}
  .btn .hand {{ position:absolute; left:50%; top:70px; margin-left:-10px; z-index:4; font-size:130px; line-height:1; filter:drop-shadow(0 8px 12px rgba(0,0,0,.4)); }}
  .chk {{ left:70px; z-index:74; display:flex; flex-direction:column; gap:26px; padding:40px 50px 42px 40px; border-radius:8px;
         background:rgba(18,18,22,.55); backdrop-filter:blur(22px) saturate(1.2); -webkit-backdrop-filter:blur(22px) saturate(1.2);
         border:1.5px solid rgba(255,255,255,.25); border-left:12px solid var(--red); }}
  .chk .row {{ display:flex; align-items:center; gap:24px; color:#fff; font-weight:800; font-size:50px; white-space:nowrap; letter-spacing:-.5px; }}
  .chk .bx {{ width:58px; height:58px; border-radius:8px; border:4px solid rgba(255,255,255,.8); display:flex; align-items:center; justify-content:center; flex:none; }}
  .chk .bx i {{ font-style:normal; font-size:38px; color:#fff; font-family:"NJ Min",sans-serif; display:block; }}
  .phone {{ top:430px; width:400px; height:800px; z-index:74; border-radius:60px; background:#111; padding:16px; box-sizing:border-box; box-shadow:0 30px 60px rgba(0,0,0,.55); transform-origin:50% 100%; }}
  .phone .scr {{ width:100%; height:100%; border-radius:46px; background:#F3F3F5; overflow:hidden; display:flex; flex-direction:column; gap:22px; }}
  .phone .top {{ display:flex; align-items:center; gap:16px; padding:46px 22px 20px; background:var(--red); color:#fff; }}
  .phone .av {{ width:64px; height:64px; border-radius:50%; background:#fff; color:var(--red); font-weight:900; font-size:34px; display:flex; align-items:center; justify-content:center; }}
  .phone .nm {{ font-weight:800; font-size:32px; }} .phone .on {{ font-weight:700; font-size:20px; opacity:.8; }}
  .phone .bb {{ margin:0 20px; padding:16px 20px; border-radius:20px; font-weight:700; font-size:28px; line-height:1.2; max-width:270px; }}
  .phone .q {{ background:#fff; color:#111; align-self:flex-start; border-bottom-left-radius:6px; box-shadow:0 2px 6px rgba(0,0,0,.08); }}
  .phone .r {{ background:#111; color:#fff; align-self:flex-end; border-bottom-right-radius:6px; }}
  .endcard {{ inset:0; z-index:78; background:rgba(10,10,12,.55); backdrop-filter:blur(26px); -webkit-backdrop-filter:blur(26px); display:flex; flex-direction:column;
             align-items:center; justify-content:center; padding-bottom:120px; }}
  .endcard img {{ height:70px; margin-bottom:60px; }}
  .endcard .pm {{ font-weight:700; font-size:40px; letter-spacing:18px; color:rgba(255,255,255,.75); margin-left:18px; }}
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
print(f"index.html (callout minimal): {len(shots)} shot, {len(cuts)} potongan, durasi {TOTAL:.2f} s")
