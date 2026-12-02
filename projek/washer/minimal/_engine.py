import json, html

W = json.load(open("timing_words.json"))
SIL = json.load(open("timing_silence.json"))

INK, TEAL, YEL, PINK, PURP = "#1B1B2F", "#12C4B0", "#FFD23F", "#FF4F8B", "#7B5CFF"
COLS = [TEAL, PINK, YEL, PURP]
MIN_SIL = 0.35        # hanya jeda >= ini dibuang (rentak semula jadi)
PRE, POST = 0.08, 0.12
TAIL, XF = 0.35, 0.3

# vis: (anchor, sumber). sumber "sync" atau (fail, media_start | "match"[, "cut"]).
# "match" = media selari dengan suara; "cut" = potongan framing tanpa transition.
SCENES = [
    dict(id="s01", name="Hook: 4 pilihan", dlg=("w9626", "9626", 0.0, 4.45), vis=[(0, "sync")],
         title=("w:empat", "4 PILIHAN!", "WASHER & DRYER"), tail=0.1),
    dict(id="s02", name="01 Front load asing + ilustrasi", dlg=("w9609", "9609", 0.0, 9.3),
         vis=[(0, "sync"), ("w:sesuai", ("w9609_dryer", "match", "cut")), ("w:secara", ("w9609_washer", "match", "cut"))],
         badge=("w:pertama", "1", "FRONT LOAD ASING", "🧺"), illus=("w:secara", "w:sebelah"), tail=1.0),
    dict(id="s03", name="02 Top load", dlg=("w9644", "9644", 0.0, 5.05), vis=[(0, "sync")],
         badge=("w:kedua", "2", "TOP LOAD", "💖"), tail=0.15),
    dict(id="s04", name="03 Washer dryer 2 in 1", dlg=("w9615", "9615", 0.0, 9.3),
         vis=[(0, "sync"), ("w:satu", ("w9615_door", "match", "cut")), ("w:tak", ("w9615_panel", "match", "cut"))],
         badge=("w:ketiga", "3", "WASHER DRYER 2 IN 1", "⚡"), sub=("w:basuh", "BASUH + KERING = 1 MESIN!"), tail=0.1),
    dict(id="s05", name="04 WashTower", dlg=("w9616", "9616", 0.0, 11.12),
         vis=[(0, "sync"), ("w:dengan", ("w9616_panel", "match", "cut")), ("w:nampak", ("w9616", "match", "cut"))],
         badge=("w:washtower", "4", "WASHTOWER", "✨"), tail=0.12),
    dict(id="s06", name="Team mana satu", dlg=("w9617", "9617", 0.0, 1.96), vis=[(0, "sync")], poll=True, tail=1.4),
    dict(id="s07", name="CTA PM Najaa", dlg=("w9625", "9625", 0.0, 4.1), vis=[(0, "sync")],
         chip=("w:pm", "PM NAJAA SEKARANG! 📩"), tail=0.15),
    dict(id="s08", name="End card", dlg=None, dur=2.6, vis=[(0, ("w9616", 1.0))], endcard=True),
]
BEATS = json.load(open("beats.json"))
POLL = [("1", "FRONT LOAD ASING", "#12C4B0"), ("2", "TOP LOAD", "#FF4F8B"), ("3", "2 IN 1", "#FFC22E"), ("4", "WASHTOWER", "#7B5CFF")]

def chunks(words, maxw=3):
    out, cur = [], []
    for w in words:
        cur.append(w)
        if len(cur) >= maxw or w["w"][-1:] in ",.?!": out.append(cur); cur = []
    if cur: out.append(cur)
    return out

shots, audios, marks, t = [], [], [], 0.0
for sc in SCENES:
    s0 = t; segs, words = [], []
    if sc["dlg"]:
        f, key, ms, me = sc["dlg"]
        ws = [dict(w) for w in W[key] if ms - 0.05 <= w["s"] < me]
        cur = ms
        for sa, sb in SIL.get(key, []):
            if sb - sa < MIN_SIL and sa > ms + 0.01 and sb < me - 0.01: continue   # jeda pendek dikekalkan
            sa2 = cur if sa <= cur + 0.01 else sa + POST
            sb2 = sb - PRE
            if sb2 <= cur:
                continue
            if sa2 >= me: break
            if sa2 > cur + 0.05: segs.append([cur, min(sa2, me)])
            cur = max(cur, sb2)
        if me > cur + 0.25: segs.append([cur, me])
        ot = s0
        for sg in segs: sg.append(ot); ot += sg[1] - sg[0]
        speech_end = ot
        def m2o(tm, segs=segs, speech_end=speech_end):
            for a_, b_, o_ in segs:
                if tm < a_: return o_
                if tm <= b_: return o_ + (tm - a_)
            return speech_end
        for w in ws:
            w["rs"] = m2o(w["s"]); w["re"] = max(m2o(w["e"]), w["rs"] + 0.08)
        words = ws
        for k, (a_, b_, o_) in enumerate(segs):
            audios.append(dict(id=f'{sc["id"]}a{k}', f=f"{f}.mp4", st=o_, d=b_ - a_, ms=a_, dn=sc.get("denoise", False)))
        dur = speech_end - s0 + sc.get("tail", 0.1)
    else:
        dur = sc["dur"]
    sc.update(s0=s0, dur=round(dur, 3), words=words, segs=segs)

    def anchor(an, s0=s0, words=words):
        if isinstance(an, (int, float)): return s0 + an
        key = an[2:].lower()
        for w in words:
            if w["w"].lower().rstrip(",.?!") == key: return w["rs"] - 0.04
        raise KeyError(f"{sc['id']}: {an}")
    def o2m(ot, segs=segs):
        for a_, b_, o_ in segs:
            if o_ <= ot < o_ + (b_ - a_): return a_ + (ot - o_)
        a_, b_, o_ = segs[-1]; return b_ + (ot - (o_ + b_ - a_))
    sc["anchor"] = anchor

    pts = [(max(s0, anchor(an)), src) for an, src in sc["vis"]] + [(s0 + dur, None)]
    for (st, src), (en, _) in zip(pts, pts[1:]):
        if en - st < 0.05: continue
        if src == "sync":
            for a_, b_, o_ in segs:
                lo, hi = max(st, o_), min(en, o_ + (b_ - a_))
                if hi - lo > 0.02: shots.append(dict(f=sc["dlg"][0], ms=a_ + (lo - o_), st=lo, d=hi - lo, sc=sc["id"], sync=True))
            last_end = max((o_ + b_ - a_ for a_, b_, o_ in segs), default=st)
            if en > last_end + 0.02:
                lo = max(st, last_end)
                if shots and shots[-1]["sc"] == sc["id"] and abs(shots[-1]["st"] + shots[-1]["d"] - lo) < 0.01 and en - lo < 0.3:
                    shots[-1]["d"] += en - lo
                else:
                    shots.append(dict(f=sc["dlg"][0], ms=segs[-1][1] + (lo - last_end), st=lo, d=en - lo, sc=sc["id"], sync=True))
        else:
            ms = o2m(st) if src[1] == "match" else src[1]
            shots.append(dict(f=src[0], ms=ms, st=st, d=en - st, sc=sc["id"], sync=False, cut=len(src) > 2 and src[2] == "cut"))
    marks.append((sc["id"], sc["name"], s0, sc["dur"]))
    t = round(s0 + dur, 3)
TOTAL = t

# Gabung shot bersambung
_m = []
for sh in shots:
    if _m and _m[-1]["f"] == sh["f"] and abs(sh["ms"] - (_m[-1]["ms"] + _m[-1]["d"])) < 0.05 and abs(sh["st"] - (_m[-1]["st"] + _m[-1]["d"])) < 0.01:
        _m[-1]["d"] += sh["d"]
    else: _m.append(sh)
shots = _m

