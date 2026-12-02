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
    dict(id="s05", name="French Door (v4)", dlg=("u_v4", "v4", 0.0, 3.1), vis=[(0, "sync")],
         chip=("w:french", "FRENCH DOOR"), tail=1.1),
    dict(id="s06", name="Design premium (v5)", dlg=("u_v5", "v5", 0.0, 3.45), vis=[(0, "sync")],
         chip=("w:design", "DESIGN PREMIUM"), tail=0.05, keep_pauses=True),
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

