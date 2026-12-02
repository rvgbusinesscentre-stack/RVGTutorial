"""Video 4 Pilihan Washer & Dryer — gaya CERIA & BERTENAGA. Enjin masa dikongsi dengan ../comp/build.py (versi fresh)."""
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


# ================= Bahagian visual: CERIA & BERTENAGA =================
els, tl, cuts = [], [], []
def sfx(id_, f, at, vol, d=0.6, track=7):
    els.append(f'<audio class="clip" id="{id_}" src="assets/{f}" data-start="{max(at,0):.3f}" data-duration="{d}" data-volume="{vol}" data-track-index="{track}"></audio>')

scene_starts = {sc["s0"] for sc in SCENES[1:]}
# ---- Shot + transition: jalur warna menyapu (antara scene), punch zoom (tukar framing)
for i, sh in enumerate(shots):
    last = i == len(shots) - 1
    d = sh["d"] + (0 if last else TAIL)
    vid = f"v{i:02d}"
    els.append(f'<video class="clip shot" id="{vid}" src="assets/{sh["f"]}.mp4" muted playsinline style="z-index:{i+1}" '
               f'data-start="{sh["st"]:.3f}" data-duration="{d:.3f}" data-media-start="{sh["ms"]:.3f}" data-track-index="0"></video>')
    if i == 0:
        tl.append(f'tl.fromTo("#{vid}",{{scale:1.3}},{{scale:1.05,duration:.5,ease:"back.out(1.6)"}},0);'); continue
    c = sh["st"]; prev = shots[i - 1]
    if prev["f"] == sh["f"] and sh["sync"] and prev["sync"]:
        tl.append(f'tl.fromTo("#{vid}",{{scale:1.14}},{{scale:1.05,duration:.25,ease:"power2.out"}},{c:.3f});')   # jump cut: punch
        cuts.append((c, "punch")); continue
    if any(abs(c - s) < 0.02 for s in scene_starts):
        k = len(cuts); sid = f"stp{i:02d}"
        cols = [COLS[(k + j) % 4] for j in range(3)]
        bars = "".join(f'<div class="bar" style="background:{cl}"></div>' for cl in cols)
        els.append(f'<div class="clip stripes" id="{sid}" data-start="{c-0.28:.3f}" data-duration="0.6" data-track-index="6">{bars}</div>')
        tl.append(f'tl.fromTo("#{sid} .bar",{{xPercent:-130}},{{xPercent:130,duration:.55,stagger:.05,ease:"power2.inOut"}},{c-0.28:.3f});')
        tl.append(f'tl.fromTo("#{vid}",{{scale:1.25,rotation:-3}},{{scale:1.05,rotation:0,duration:.4,ease:"back.out(1.8)"}},{c:.3f});')
        sfx(f"sx{i:02d}", "swish.wav", c - 0.25, 0.22, 0.6)
        cuts.append((c, "stripes"))
    else:
        tl.append(f'tl.fromTo("#{vid}",{{scale:1.22}},{{scale:1.05,duration:.3,ease:"power3.out"}},{c:.3f});')
        cuts.append((c, "punch-reframe"))

# ---- Denyutan ikut beat (setiap 2 ketukan), pada lapisan stage
for k, bt in enumerate(BEATS):
    if k % 2 or bt > TOTAL - 0.3: continue
    tl.append(f'tl.fromTo("#stage",{{scale:1.022}},{{scale:1,duration:.32,ease:"power2.out"}},{bt:.3f});')

# ---- Dialog
for au in audios:
    els.append(f'<audio class="clip" id="{au["id"]}" src="assets/{au["f"].replace(".mp4", "_vo.wav")}" '
               f'data-start="{au["st"]:.3f}" data-duration="{au["d"]:.3f}" data-media-start="{au["ms"]:.3f}" data-volume="1" data-track-index="5"></audio>')

ROT = [-3, 2, -2, 3]
for si, sc in enumerate(SCENES):
    s0, dur, A = sc["s0"], sc["dur"], sc["anchor"]; end = s0 + dur
    groups = chunks(sc["words"])
    for gi, g in enumerate(groups):
        cid = f'{sc["id"]}c{gi}'
        a = g[0]["rs"]; b = min(g[-1]["re"] + 0.2, end)
        if gi + 1 < len(groups): b = min(b, groups[gi + 1][0]["rs"])
        spans = "".join(f'<span class="w" id="{cid}w{j}">{html.escape(w["w"].rstrip(",.").upper())}</span>' for j, w in enumerate(g))
        els.append(f'<div class="clip cap" id="{cid}" data-start="{a:.3f}" data-duration="{max(b-a,0.1):.3f}" data-track-index="2">{spans}</div>')
        for j, w in enumerate(g):
            wid = f"#{cid}w{j}"; hl = COLS[(gi + j) % 4]
            tl.append(f'tl.fromTo("{wid}",{{opacity:0,scale:.3,y:30}},{{opacity:1,scale:1.15,y:0,duration:.16,ease:"back.out(3)"}},{w["rs"]:.3f});')
            tl.append(f'tl.to("{wid}",{{backgroundColor:"{hl}",rotation:{ROT[(gi+j)%4]},duration:.06}},{w["rs"]:.3f});')
            nxt = g[j + 1]["rs"] if j + 1 < len(g) else None
            if nxt: tl.append(f'tl.to("{wid}",{{backgroundColor:"rgba(0,0,0,0)",rotation:0,scale:1,duration:.08}},{nxt:.3f});')
            else: tl.append(f'tl.to("{wid}",{{scale:1,duration:.12}},{w["rs"]+0.16:.3f});')
    if "title" in sc:
        an, l1, l2 = sc["title"]; a = A(an); tid = sc["id"] + "t"
        els.append(f'<div class="clip title" id="{tid}" data-start="{a:.3f}" data-duration="{end-a:.3f}" data-track-index="3">'
                   f'<div class="t1">{html.escape(l1)}</div><div class="t2">{html.escape(l2)}</div><div class="em em1">🫧</div><div class="em em2">✨</div></div>')
        tl.append(f'tl.from("#{tid} .t1",{{scale:0,rotation:-25,duration:.55,ease:"back.out(2.2)"}},{a:.3f});')
        tl.append(f'tl.from("#{tid} .t2",{{scale:0,rotation:15,duration:.5,ease:"back.out(2.2)"}},{a+0.2:.3f});')
        tl.append(f'tl.from("#{tid} .em",{{scale:0,duration:.4,stagger:.1,ease:"back.out(3)"}},{a+0.35:.3f});')
        tl.append(f'tl.to("#{tid} .t1",{{rotation:-1,duration:.25,yoyo:true,repeat:{int((end-a-0.6)/0.25)},ease:"sine.inOut"}},{a+0.6:.3f});')
        sfx(f"{tid}sx", "pop.wav", a, 0.35, 0.4)
    if "badge" in sc:
        an, num, txt, emo = sc["badge"]; a = A(an); bid = sc["id"] + "b"; col = COLS[(int(num) - 1) % 4]
        els.append(f'<div class="clip badge" id="{bid}" data-start="{a:.3f}" data-duration="{end-a:.3f}" data-track-index="3">'
                   f'<div class="num" style="background:{col}">{num}</div><div class="lbl">{html.escape(txt)}</div><div class="emo">{emo}</div></div>')
        tl.append(f'tl.from("#{bid} .num",{{scale:0,rotation:-200,duration:.55,ease:"back.out(2)"}},{a:.3f});')
        tl.append(f'tl.from("#{bid} .lbl",{{scale:0,x:-80,duration:.45,ease:"back.out(2.2)",transformOrigin:"0% 50%"}},{a+0.12:.3f});')
        tl.append(f'tl.from("#{bid} .emo",{{scale:0,rotation:40,duration:.4,ease:"back.out(3)"}},{a+0.3:.3f});')
        tl.append(f'tl.to("#{bid} .emo",{{y:-14,rotation:10,duration:.5,yoyo:true,repeat:{int((end-a)/0.5)},ease:"sine.inOut"}},{a+0.7:.3f});')
        sfx(f"{bid}sx", "pop.wav", a, 0.32, 0.4)
    if "sub" in sc:
        an, txt = sc["sub"]; a = A(an); sid = sc["id"] + "s"
        els.append(f'<div class="clip subchip" id="{sid}" data-start="{a:.3f}" data-duration="{end-a:.3f}" data-track-index="3">{html.escape(txt)}</div>')
        tl.append(f'tl.from("#{sid}",{{scale:0,rotation:-10,duration:.45,ease:"back.out(2.4)"}},{a:.3f});')
        sfx(f"{sid}sx", "pop.wav", a, 0.25, 0.4)
    if "illus" in sc:
        a1 = A(sc["illus"][0]); a2 = A(sc["illus"][1]); iid = sc["id"] + "i"
        # Bilik dobi imaginasi (CSS + emoji) — produk sebenar daripada IMG_9609, dilabel ilustrasi
        els.append(f'<div class="clip illus" id="{iid}" data-start="{a1:.3f}" data-duration="{end-a1:.3f}" data-track-index="4">'
                   f'<div class="card"><div class="wall"></div><div class="floor"></div>'
                   f'<div class="shelf"><span>🧴</span><span>🧼</span><span>🧺</span></div><div class="towel">🧻</div>'
                   f'<div class="deco plant">🪴</div><div class="deco basket">🧺</div><div class="deco sock">🧦</div>'
                   f'<img class="dry" src="assets/st_dryer.png" alt="dryer"><img class="was" src="assets/st_washer.png" alt="washer">'
                   f'<div class="plus">+</div>'
                   f'<div class="tag tdry">DRYER</div><div class="tag twas">WASHER</div>'
                   f'<div class="lab lab1">⬆️ STACKING</div><div class="lab lab2">↔️ SEBELAH MENYEBELAH</div>'
                   f'<div class="note">ilustrasi susunan</div></div></div>')
        S = .46                         # skala sticker; lantai pada y=690
        WX, WY = 358, 690 - 668 * S     # washer (494x668)
        DX, DY = 352, WY - 698 * S      # dryer (520x698) di atas washer
        PX, PY = 472 - 48, WY - 48      # tanda + pada sambungan
        tl.append(f'tl.from("#{iid} .card",{{scale:.4,opacity:0,rotation:-6,duration:.5,ease:"back.out(1.8)"}},{a1:.3f});')
        tl.append(f'tl.from("#{iid} .deco, #{iid} .shelf span, #{iid} .towel",{{scale:0,duration:.3,stagger:.05,ease:"back.out(3)"}},{a1+0.15:.3f});')
        tl.append(f'tl.fromTo("#{iid} .was",{{x:{WX},y:1300,scale:{S}}},{{x:{WX},y:{WY:.0f},scale:{S},duration:.45,ease:"back.out(1.6)"}},{a1+0.1:.3f});')
        tl.append(f'tl.fromTo("#{iid} .dry",{{x:{DX},y:-700,scale:{S}}},{{x:{DX},y:{DY:.0f},scale:{S},duration:.55,ease:"bounce.out"}},{a1+0.3:.3f});')
        tl.append(f'tl.fromTo("#{iid} .plus",{{x:{PX},y:{PY:.0f},scale:0,rotation:-180}},{{x:{PX},y:{PY:.0f},scale:1,rotation:0,duration:.45,ease:"back.out(2.6)"}},{a1+0.75:.3f});')
        tl.append(f'tl.from("#{iid} .lab1",{{scale:0,duration:.35,ease:"back.out(2.5)"}},{a1+0.55:.3f});')
        tl.append(f'tl.fromTo("#{iid} .tdry",{{x:640,y:{DY+120:.0f},scale:0}},{{x:640,y:{DY+120:.0f},scale:1,duration:.35,ease:"back.out(2.5)"}},{a1+0.6:.3f});')
        tl.append(f'tl.fromTo("#{iid} .twas",{{x:640,y:{WY+120:.0f},scale:0}},{{x:640,y:{WY+120:.0f},scale:1,duration:.35,ease:"back.out(2.5)"}},{a1+0.7:.3f});')
        sfx(f"{iid}sx1", "pop.wav", a1 + 0.5, 0.3, 0.4); sfx(f"{iid}sx1b", "pop.wav", a1 + 0.8, 0.25, 0.4, track=8)
        # Susunan 2: sebelah menyebelah, + di tengah
        WX2, DX2 = 150, 560
        tl.append(f'tl.to("#{iid} .lab1",{{scale:0,duration:.2}},{a2:.3f});')
        tl.append(f'tl.to("#{iid} .dry",{{x:{DX2},y:{690-698*S:.0f},duration:.6,ease:"back.inOut(1.4)"}},{a2:.3f});')
        tl.append(f'tl.to("#{iid} .was",{{x:{WX2},duration:.6,ease:"back.inOut(1.4)"}},{a2+0.05:.3f});')
        tl.append(f'tl.to("#{iid} .plus",{{x:{(WX2+494*S+DX2)/2-48:.0f},y:{690-668*S/2-48:.0f},rotation:360,duration:.6,ease:"back.inOut(1.4)"}},{a2:.3f});')
        tl.append(f'tl.to("#{iid} .twas",{{x:{WX2+40},y:{WY-70:.0f},duration:.5,ease:"power2.inOut"}},{a2:.3f}); tl.to("#{iid} .tdry",{{x:{DX2+60},y:{690-698*S-70:.0f},duration:.5,ease:"power2.inOut"}},{a2:.3f});')
        tl.append(f'tl.from("#{iid} .lab2",{{scale:0,duration:.35,ease:"back.out(2.5)"}},{a2+0.45:.3f});')
        tl.append(f'tl.to("#{iid} .plus",{{scale:1.18,duration:.25,yoyo:true,repeat:5,ease:"sine.inOut"}},{a2+0.7:.3f});')
        sfx(f"{iid}sx2", "swish.wav", a2, 0.25, 0.6); sfx(f"{iid}sx3", "pop.wav", a2 + 0.45, 0.3, 0.4)
        tl.append(f'tl.to("#{iid}",{{scale:.85,opacity:0,duration:.25}},{end-0.25:.3f});')
    if "chip" in sc:
        an, txt = sc["chip"]; a = A(an); cid = sc["id"] + "k"
        els.append(f'<div class="clip ctachip" id="{cid}" data-start="{a:.3f}" data-duration="{end-a:.3f}" data-track-index="3">{html.escape(txt)}</div>')
        tl.append(f'tl.from("#{cid}",{{scale:0,rotation:-12,duration:.5,ease:"back.out(2.4)"}},{a:.3f});')
        tl.append(f'tl.to("#{cid}",{{scale:1.06,duration:.25,yoyo:true,repeat:{int((end-a-0.5)/0.25)},ease:"sine.inOut"}},{a+0.5:.3f});')
        sfx(f"{cid}sx", "pop.wav", a, 0.35, 0.4)
    if sc.get("poll"):
        pid = sc["id"] + "p"; a = s0 + 0.15
        rows = "".join(f'<div class="opt" style="--c:{cl}"><span class="n">{n}</span>{html.escape(x)}</div>' for n, x, cl in POLL)
        els.append(f'<div class="clip poll" id="{pid}" data-start="{a:.3f}" data-duration="{end-a:.3f}" data-track-index="3">'
                   f'<div class="q">TEAM MANA SATU? 🤔</div>{rows}<div class="hint">KOMEN 1, 2, 3 ATAU 4! 👇</div></div>')
        tl.append(f'tl.from("#{pid} .q",{{scale:0,rotation:-8,duration:.45,ease:"back.out(2.2)"}},{a:.3f});')
        tl.append(f'tl.from("#{pid} .opt",{{x:-700,rotation:-6,duration:.4,stagger:.11,ease:"back.out(1.6)"}},{a+0.2:.3f});')
        tl.append(f'tl.from("#{pid} .hint",{{scale:0,duration:.35,ease:"back.out(2.5)"}},{a+0.85:.3f});')
        for k in range(4): sfx(f"{pid}sx{k}", "pop.wav", a + 0.2 + k * 0.11, 0.2, 0.4, track=7 + k % 2)
    if sc.get("endcard"):
        eid = sc["id"] + "e"
        els.append(f'<div class="clip endcard" id="{eid}" data-start="{s0:.3f}" data-duration="{dur:.3f}" data-track-index="4">'
                   f'<div class="card"><img src="assets/lg_subscribe_badge.png" alt="LG Subscribe">'
                   f'<div class="pm">PM</div><div class="nm">NAJAA</div><div class="ln">untuk info lebih lanjut 📩</div></div>'
                   f'<div class="cf c1">🎉</div><div class="cf c2">✨</div><div class="cf c3">🫧</div></div>')
        tl.append(f'tl.from("#{eid}",{{opacity:0,duration:.25}},{s0:.3f});')
        tl.append(f'tl.from("#{eid} .card",{{scale:0,rotation:-12,duration:.6,ease:"back.out(1.8)"}},{s0+0.05:.3f});')
        tl.append(f'tl.from("#{eid} .nm",{{scale:.3,duration:.5,ease:"elastic.out(1,.5)"}},{s0+0.35:.3f});')
        tl.append(f'tl.from("#{eid} .cf",{{scale:0,rotation:90,duration:.45,stagger:.1,ease:"back.out(3)"}},{s0+0.4:.3f});')
        sfx("ecsx", "pop.wav", s0 + 0.35, 0.35, 0.4)
        tl.append(f'tl.to("#logo",{{opacity:0,duration:.2}},{s0:.3f});')

els.append(f'<div class="clip grade" id="grade" data-start="0" data-duration="{TOTAL:.3f}" data-track-index="1"></div>')
els.append(f'<div class="clip logo" id="logo" data-start="0" data-duration="{TOTAL:.3f}" data-track-index="8"><img src="assets/lg_subscribe_badge.png" alt="LG Subscribe"></div>')
tl.append('tl.from("#logo img",{y:-60,scale:.5,duration:.6,ease:"back.out(2)"},0.1);')

json.dump([dict(id=i, name=n, start=round(s, 3), dur=d) for i, n, s, d in marks], open("scenes.json", "w"), indent=1, ensure_ascii=False)
json.dump([dict(t=round(c, 3), type=x) for c, x in cuts], open("cuts.json", "w"), indent=1)

vids = [e for e in els if e.startswith("<video")]; rest = [e for e in els if not e.startswith("<video")]
page = f"""<!doctype html>
<html><head><meta charset="utf-8">
<style>
  @font-face {{ font-family:"NJ Fun"; src:url("assets/fonts/fredoka-latin-600-normal.woff2") format("woff2"); font-weight:600; }}
  @font-face {{ font-family:"NJ Fun"; src:url("assets/fonts/fredoka-latin-700-normal.woff2") format("woff2"); font-weight:700; }}
  @font-face {{ font-family:"NJ Emoji"; src:url("assets/fonts/NotoColorEmoji.ttf") format("truetype"); }}
  :root {{ --ink:{INK}; --teal:{TEAL}; --yel:{YEL}; --pink:{PINK}; --purp:{PURP}; }}
  html,body {{ margin:0; background:#fff; }}
  #root {{ position:relative; width:1080px; height:1920px; overflow:hidden; background:var(--yel); font-family:"NJ Fun","NJ Emoji",sans-serif; }}
  #stage {{ position:absolute; inset:0; transform-origin:50% 50%; }}
  .clip {{ position:absolute; }}
  .shot {{ left:0; top:0; width:1080px; height:1920px; object-fit:cover; transform-origin:50% 50%;
          filter:saturate(1.18) contrast(1.05) brightness(1.04); }}
  .grade {{ inset:0; z-index:50; pointer-events:none;
           background:linear-gradient(180deg,rgba(27,27,47,.35) 0%,rgba(27,27,47,0) 18%,rgba(27,27,47,0) 64%,rgba(27,27,47,.35) 100%); }}
  .stripes {{ inset:-200px; z-index:65; pointer-events:none; display:flex; flex-direction:column; transform:rotate(-12deg); }}
  .stripes .bar {{ flex:1; }}
  .logo {{ left:0; right:0; top:180px; z-index:80; display:flex; justify-content:center; }}
  .logo img {{ height:62px; filter:drop-shadow(0 5px 0 rgba(27,27,47,.9)); }}
  .cap {{ left:40px; right:110px; top:1290px; z-index:70; text-align:center; font-weight:700; font-size:80px; line-height:1.2; color:#fff;
          -webkit-text-stroke:10px var(--ink); paint-order:stroke fill; }}
  .cap .w {{ display:inline-block; margin:0 6px; padding:0 14px 4px; border-radius:18px; border:0 solid var(--ink); }}
  .title {{ left:50px; right:110px; top:300px; z-index:70; display:flex; flex-direction:column; align-items:center; }}
  .title .t1 {{ font-weight:700; font-size:150px; line-height:1; color:var(--yel); -webkit-text-stroke:14px var(--ink); paint-order:stroke fill;
               text-shadow:0 12px 0 var(--ink); transform:rotate(-4deg); }}
  .title .t2 {{ margin-top:10px; background:var(--pink); color:#fff; font-weight:700; font-size:66px; padding:10px 34px 16px; border-radius:22px;
               border:7px solid var(--ink); box-shadow:0 10px 0 var(--ink); transform:rotate(3deg); }}
  .title .em {{ position:absolute; font-size:90px; }}
  .title .em1 {{ left:-10px; top:-40px; }} .title .em2 {{ right:-10px; top:150px; }}
  .badge {{ left:50px; top:300px; z-index:70; display:flex; align-items:center; gap:14px; }}
  .badge .num {{ width:130px; height:130px; border-radius:50%; color:#fff; font-weight:700; font-size:88px; display:flex; align-items:center; justify-content:center;
                border:8px solid var(--ink); box-shadow:0 9px 0 var(--ink); -webkit-text-stroke:6px var(--ink); paint-order:stroke fill; }}
  .badge .lbl {{ background:#fff; color:var(--ink); font-weight:700; font-size:54px; padding:12px 30px 16px; border-radius:22px; border:7px solid var(--ink);
                box-shadow:0 9px 0 var(--ink); white-space:nowrap; transform:rotate(-2deg); }}
  .badge .emo {{ font-size:84px; margin-left:4px; }}
  .subchip {{ left:120px; top:470px; z-index:70; background:var(--yel); color:var(--ink); font-weight:700; font-size:46px; padding:10px 28px 14px; border-radius:20px;
             border:6px solid var(--ink); box-shadow:0 8px 0 var(--ink); transform:rotate(2deg); }}
  .illus {{ left:60px; right:60px; top:470px; height:800px; z-index:68; }}
  .illus .card {{ position:absolute; inset:0; border-radius:44px; border:8px solid var(--ink); box-shadow:0 14px 0 var(--ink); overflow:hidden; background:#DDF6F1; }}
  .illus .wall {{ position:absolute; left:0; right:0; top:0; height:690px;
                 background:linear-gradient(90deg,rgba(255,255,255,.55) 2px,transparent 2px) 0 0/96px 96px,
                            linear-gradient(0deg,rgba(255,255,255,.55) 2px,transparent 2px) 0 0/96px 96px,
                            linear-gradient(180deg,#CFF3EC,#E9FBF7); }}
  .illus .floor {{ position:absolute; left:0; right:0; top:690px; bottom:0;
                  background:repeating-linear-gradient(90deg,#E8B77C 0 120px,#DDA866 120px 124px); border-top:6px solid var(--ink); }}
  .illus .shelf {{ position:absolute; left:28px; top:120px; width:230px; height:14px; background:#B9845A; border:5px solid var(--ink); border-radius:8px;
                  display:flex; justify-content:space-around; align-items:flex-end; }}
  .illus .shelf span {{ font-size:58px; line-height:1; margin-bottom:12px; display:inline-block; }}
  .illus .towel {{ position:absolute; right:40px; top:110px; font-size:70px; }}
  .illus .deco {{ position:absolute; font-size:110px; line-height:1; }}
  .illus .plant {{ left:20px; top:570px; }} .illus .basket {{ right:16px; top:590px; font-size:96px; }} .illus .sock {{ right:150px; top:650px; font-size:54px; transform:rotate(-20deg); }}
  .illus img {{ position:absolute; left:0; top:0; transform-origin:0 0; z-index:2; filter:drop-shadow(0 10px 0 rgba(27,27,47,.35)); }}
  .illus .plus {{ position:absolute; left:0; top:0; z-index:4; width:96px; height:96px; border-radius:50%; background:var(--yel); border:7px solid var(--ink);
                 box-shadow:0 7px 0 var(--ink); color:var(--ink); font-weight:700; font-size:86px; line-height:82px; text-align:center; }}
  .illus .lab {{ position:absolute; left:0; right:0; margin:0 auto; width:max-content; top:712px; z-index:5; background:var(--teal); color:#fff; font-weight:700; font-size:46px;
                padding:4px 26px 8px; border-radius:18px; border:6px solid var(--ink); }}
  .illus .lab2 {{ background:var(--pink); font-size:42px; }}
  .illus .tag {{ position:absolute; left:0; top:0; z-index:5; background:#fff; color:var(--ink); font-weight:700; font-size:32px; padding:3px 14px 6px; border-radius:14px; border:5px solid var(--ink); }}
  .illus .note {{ position:absolute; right:20px; top:14px; z-index:5; font-weight:600; font-size:24px; color:rgba(27,27,47,.55); }}
  .poll {{ left:110px; right:110px; top:270px; z-index:72; display:flex; flex-direction:column; gap:12px; }}
  .poll .q {{ align-self:center; background:var(--yel); color:var(--ink); font-weight:700; font-size:58px; padding:8px 30px 12px; border-radius:22px; border:7px solid var(--ink);
             box-shadow:0 8px 0 var(--ink); transform:rotate(-2deg); margin-bottom:4px; }}
  .poll .opt {{ background:#fff; color:var(--ink); font-weight:700; font-size:42px; padding:6px 22px 10px 8px; border-radius:22px; border:6px solid var(--ink);
               display:flex; align-items:center; gap:16px; box-shadow:0 6px 0 var(--ink); }}
  .poll .opt .n {{ width:62px; height:62px; border-radius:50%; background:var(--c); color:#fff; display:flex; align-items:center; justify-content:center; font-size:40px;
                  border:5px solid var(--ink); -webkit-text-stroke:4px var(--ink); paint-order:stroke fill; }}
  .poll .hint {{ align-self:center; background:var(--pink); color:#fff; font-weight:700; font-size:40px; padding:6px 24px 10px; border-radius:18px; border:6px solid var(--ink); transform:rotate(2deg); }}
  .ctachip {{ left:0; right:0; margin:0 auto; width:max-content; top:330px; z-index:72; background:var(--pink); color:#fff; font-weight:700; font-size:66px;
             padding:12px 38px 18px; border-radius:26px; border:8px solid var(--ink); box-shadow:0 10px 0 var(--ink); }}
  .endcard {{ inset:0; z-index:78; display:flex; align-items:center; justify-content:center;
             background:repeating-linear-gradient(-12deg,var(--yel) 0 90px,#ffe36e 90px 180px); }}
  .endcard .card {{ background:#fff; border-radius:44px; border:9px solid var(--ink); box-shadow:0 16px 0 var(--ink); padding:50px 64px 56px; display:flex; flex-direction:column;
                   align-items:center; margin-bottom:120px; transform:rotate(-2deg); }}
  .endcard img {{ height:76px; margin-bottom:26px; }}
  .endcard .pm {{ color:var(--pink); font-weight:700; font-size:56px; letter-spacing:14px; margin-left:14px; }}
  .endcard .nm {{ color:var(--teal); font-weight:700; font-size:200px; line-height:.95; -webkit-text-stroke:12px var(--ink); paint-order:stroke fill; text-shadow:0 10px 0 var(--ink); }}
  .endcard .ln {{ margin-top:22px; color:#fff; background:var(--purp); font-weight:700; font-size:40px; padding:8px 26px 12px; border-radius:18px; border:6px solid var(--ink); }}
  .endcard .cf {{ position:absolute; font-size:110px; }}
  .endcard .c1 {{ left:90px; top:520px; }} .endcard .c2 {{ right:90px; top:640px; }} .endcard .c3 {{ left:140px; top:1240px; }}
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
  gsap.set(".shot",{{scale:1.05}});
  const tl = gsap.timeline({{ paused: true }});
{chr(10).join("  " + x for x in tl)}
  window.__timelines = window.__timelines || {{}};
  window.__timelines["root"] = tl;
</script>
</body></html>
"""
open("index.html", "w").write(page)
print(f"index.html (ceria): {len(shots)} shot, {len(cuts)} potongan, durasi {TOTAL:.2f} s")
for i, n, s, d in marks: print(f"  {i} {s:6.2f}–{s+d:6.2f}  {n}")
print(cuts)
