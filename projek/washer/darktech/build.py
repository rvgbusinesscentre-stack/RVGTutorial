"""Video 4 Pilihan Washer & Dryer — gaya DARK TECH. Enjin masa dikongsi (../ceria/_engine.py)."""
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


# ================= Bahagian visual: DARK TECH =================
BG, CYAN, BLUE, MAG = "#05070D", "#00E5FF", "#2979FF", "#FF2D95"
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
    tl.append(f'tl.fromTo("#{vid}",{{scale:1.03}},{{scale:1.09,duration:{d:.3f},ease:"none"}},{sh["st"]:.3f});')
    if i == 0:
        tl.append(f'tl.fromTo("#{vid}",{{opacity:0}},{{opacity:1,duration:.5,ease:"steps(5)"}},0);'); continue
    c = sh["st"]
    if any(abs(c - s) < 0.02 for s in scene_starts):
        # Imbasan: garis cyan menyapu ke bawah, shot baharu didedahkan di belakangnya + gegaran glitch
        sid = f"scan{i:02d}"
        els.append(f'<div class="clip scanline" id="{sid}" data-start="{c:.3f}" data-duration="0.5" data-track-index="6"></div>')
        tl.append(f'tl.fromTo("#{vid}",{{clipPath:"inset(0% 0% 100% 0%)"}},{{clipPath:"inset(0% 0% 0% 0%)",duration:.45,ease:"power2.inOut"}},{c:.3f});')
        tl.append(f'tl.fromTo("#{sid}",{{y:0,opacity:1}},{{y:1920,opacity:1,duration:.45,ease:"power2.inOut"}},{c:.3f});')
        for k, dx in enumerate([14, -10, 6, 0]):
            tl.append(f'tl.to("#{vid}",{{x:{dx},duration:.04,ease:"none"}},{c+0.45+k*0.04:.3f});')
        sfx(f"sx{i:02d}", "swish.wav", c - 0.05, 0.18, 0.6)
        cuts.append((c, "scan"))
    else:
        tl.append(f'tl.fromTo("#{vid}",{{opacity:.2}},{{opacity:1,duration:.16,ease:"steps(4)"}},{c:.3f});')   # kelip HUD
        cuts.append((c, "flicker"))

for au in audios:
    els.append(f'<audio class="clip" id="{au["id"]}" src="assets/{au["f"].replace(".mp4", "_vo.wav")}" '
               f'data-start="{au["st"]:.3f}" data-duration="{au["d"]:.3f}" data-media-start="{au["ms"]:.3f}" data-volume="1" data-track-index="5"></audio>')

model_no = {"s02": "01", "s03": "02", "s04": "03", "s05": "04"}
for si, sc in enumerate(SCENES):
    s0, dur, A = sc["s0"], sc["dur"], sc["anchor"]; end = s0 + dur
    groups = chunks(sc["words"])
    for gi, g in enumerate(groups):
        cid = f'{sc["id"]}c{gi}'
        a = g[0]["rs"]; b = min(g[-1]["re"] + 0.2, end)
        if gi + 1 < len(groups): b = min(b, groups[gi + 1][0]["rs"])
        spans = "".join(f'<span class="w" id="{cid}w{j}">{html.escape(w["w"].rstrip(",.").upper())}</span>' for j, w in enumerate(g))
        els.append(f'<div class="clip cap" id="{cid}" data-start="{a:.3f}" data-duration="{max(b-a,0.1):.3f}" data-track-index="2">{spans}</div>')
        tl.append(f'tl.fromTo("#{cid}",{{opacity:0}},{{opacity:1,duration:.12,ease:"steps(3)"}},{a:.3f});')
        for j, w in enumerate(g):
            tl.append(f'tl.to("#{cid}w{j}",{{color:"{CYAN}",textShadow:"0 0 18px rgba(0,229,255,.9)",duration:.06}},{w["rs"]:.3f});')
            nxt = g[j + 1]["rs"] if j + 1 < len(g) else None
            if nxt: tl.append(f'tl.to("#{cid}w{j}",{{color:"#ffffff",textShadow:"0 0 10px rgba(0,229,255,.25)",duration:.1}},{nxt:.3f});')
    # HUD bawah kiri: kod model
    if sc["id"] in model_no:
        hid = sc["id"] + "h"
        els.append(f'<div class="clip hudcode" id="{hid}" data-start="{s0:.3f}" data-duration="{dur:.3f}" data-track-index="3">MODEL_{model_no[sc["id"]]} / 04 · LG_SUBSCRIBE</div>')
    if "title" in sc:
        an, l1, l2 = sc["title"]; a = A(an); tid = sc["id"] + "t"
        els.append(f'<div class="clip title" id="{tid}" data-start="{a:.3f}" data-duration="{end-a:.3f}" data-track-index="3">'
                   f'<div class="pre">// SCAN_COMPLETE</div><div class="t1">4 PILIHAN</div><div class="t2">WASHER &amp; DRYER<span class="cur">_</span></div></div>')
        tl.append(f'tl.from("#{tid} .pre",{{clipPath:"inset(0% 100% 0% 0%)",duration:.35,ease:"steps(10)"}},{a:.3f});')
        tl.append(f'tl.from("#{tid} .t1",{{opacity:0,duration:.3,ease:"steps(6)"}},{a+0.15:.3f});')
        tl.append(f'tl.fromTo("#{tid} .t1",{{x:-12}},{{x:0,duration:.25,ease:"steps(5)"}},{a+0.15:.3f});')
        tl.append(f'tl.from("#{tid} .t2",{{clipPath:"inset(0% 100% 0% 0%)",duration:.6,ease:"steps(16)"}},{a+0.4:.3f});')
        tl.append(f'tl.to("#{tid} .cur",{{opacity:0,duration:.01,yoyo:true,repeat:{int((end-a)/0.4)*2},repeatDelay:.4}},{a+1.0:.3f});')
        sfx(f"{tid}sx", "pop.wav", a, 0.18, 0.4)
    if "badge" in sc:
        an, num, txt, _ = sc["badge"]; a = A(an); bid = sc["id"] + "b"
        els.append(f'<div class="clip badge" id="{bid}" data-start="{a:.3f}" data-duration="{end-a:.3f}" data-track-index="3">'
                   f'<i class="c tl"></i><i class="c tr"></i><i class="c bl"></i><i class="c br"></i>'
                   f'<div class="code">MODEL_0{num}</div><div class="lbl">{html.escape(txt)}</div></div>')
        tl.append(f'tl.from("#{bid}",{{scaleX:0,duration:.35,ease:"power3.out",transformOrigin:"0% 50%"}},{a:.3f});')
        tl.append(f'tl.from("#{bid} .code, #{bid} .lbl",{{opacity:0,duration:.3,stagger:.1,ease:"steps(5)"}},{a+0.25:.3f});')
        tl.append(f'tl.fromTo("#{bid}",{{x:-10}},{{x:0,duration:.2,ease:"steps(4)"}},{a+0.3:.3f});')
        sfx(f"{bid}sx", "pop.wav", a, 0.16, 0.4)
    if "sub" in sc:
        an, txt = sc["sub"]; a = A(an); sid = sc["id"] + "s"
        els.append(f'<div class="clip subchip" id="{sid}" data-start="{a:.3f}" data-duration="{end-a:.3f}" data-track-index="3">&gt; {html.escape(txt.replace("!", ""))}</div>')
        tl.append(f'tl.from("#{sid}",{{clipPath:"inset(0% 100% 0% 0%)",duration:.5,ease:"steps(14)"}},{a:.3f});')
    if "illus" in sc:
        a1 = A(sc["illus"][0]); a2 = A(sc["illus"][1]); iid = sc["id"] + "i"
        els.append(f'<div class="clip illus" id="{iid}" data-start="{a1:.3f}" data-duration="{end-a1:.3f}" data-track-index="4">'
                   f'<div class="card"><i class="c tl"></i><i class="c tr"></i><i class="c bl"></i><i class="c br"></i>'
                   f'<img class="stk" src="assets/ref_stack.png" alt="bertindih"><img class="sid" src="assets/ref_side.png" alt="sebelah menyebelah">'
                   f'<div class="ring r1"></div><div class="ring r2"></div><div class="sweep"></div>'
                   f'<div class="lab lab1">CONFIG_A // STACKING</div><div class="lab lab2">CONFIG_B // SEBELAH MENYEBELAH</div><div class="note">ILUSTRASI SUSUNAN</div></div></div>')
        tl.append(f'tl.from("#{iid} .card",{{scaleY:0,duration:.4,ease:"power3.out"}},{a1:.3f});')
        tl.append(f'tl.fromTo("#{iid} .stk",{{opacity:0}},{{opacity:1,duration:.4,ease:"steps(8)"}},{a1+0.25:.3f});')
        tl.append(f'tl.fromTo("#{iid} .sweep",{{y:0,opacity:1}},{{y:760,opacity:0,duration:.8,ease:"power1.inOut"}},{a1+0.25:.3f});')
        tl.append(f'tl.from("#{iid} .lab1",{{clipPath:"inset(0% 100% 0% 0%)",duration:.45,ease:"steps(14)"}},{a1+0.5:.3f});')
        for k in range(2):
            tl.append(f'tl.fromTo("#{iid} .r1",{{scale:.4,opacity:1}},{{scale:1.6,opacity:0,duration:.7,ease:"power2.out"}},{a1+0.7+k*0.5:.3f});')
        tl.append(f'tl.to("#{iid} .stk, #{iid} .lab1",{{opacity:0,duration:.2,ease:"steps(4)"}},{a2:.3f});')
        tl.append(f'tl.fromTo("#{iid} .sid",{{opacity:0}},{{opacity:1,duration:.4,ease:"steps(8)"}},{a2+0.15:.3f});')
        tl.append(f'tl.fromTo("#{iid} .sweep",{{y:0,opacity:1}},{{y:760,opacity:0,duration:.8,ease:"power1.inOut",immediateRender:false}},{a2+0.15:.3f});')
        tl.append(f'tl.from("#{iid} .lab2",{{clipPath:"inset(0% 100% 0% 0%)",duration:.5,ease:"steps(16)"}},{a2+0.4:.3f});')
        for k in range(int((end - a2 - 0.9) / 0.5)):
            tl.append(f'tl.fromTo("#{iid} .r2",{{scale:.4,opacity:1}},{{scale:1.6,opacity:0,duration:.7,ease:"power2.out"}},{a2+0.7+k*0.5:.3f});')
        sfx(f"{iid}sx1", "pop.wav", a1 + 0.5, 0.15, 0.4); sfx(f"{iid}sx2", "swish.wav", a2, 0.15, 0.6)
        tl.append(f'tl.to("#{iid}",{{opacity:0,duration:.2,ease:"steps(4)"}},{end-0.2:.3f});')
    if "chip" in sc:
        an, txt = sc["chip"]; a = A(an); cid = sc["id"] + "k"
        els.append(f'<div class="clip ctachip" id="{cid}" data-start="{a:.3f}" data-duration="{end-a:.3f}" data-track-index="3">&gt; PM NAJAA SEKARANG<span class="cur">_</span></div>')
        tl.append(f'tl.from("#{cid}",{{clipPath:"inset(0% 100% 0% 0%)",duration:.5,ease:"steps(16)"}},{a:.3f});')
        tl.append(f'tl.to("#{cid} .cur",{{opacity:0,duration:.01,yoyo:true,repeat:{int((end-a)/0.4)*2},repeatDelay:.4}},{a+0.5:.3f});')
        sfx(f"{cid}sx", "pop.wav", a, 0.18, 0.4)
    if sc.get("poll"):
        pid = sc["id"] + "p"; a = s0 + 0.15
        rows = "".join(f'<div class="opt"><span class="n">[0{n}]</span>{html.escape(x)}</div>' for n, x, _ in POLL)
        els.append(f'<div class="clip poll" id="{pid}" data-start="{a:.3f}" data-duration="{end-a:.3f}" data-track-index="3">'
                   f'<i class="c tl"></i><i class="c tr"></i><i class="c bl"></i><i class="c br"></i>'
                   f'<div class="q">PILIH MODEL KORANG?</div>{rows}<div class="hint">&gt; KOMEN 1 / 2 / 3 / 4</div></div>')
        tl.append(f'tl.from("#{pid}",{{scaleY:0,duration:.35,ease:"power3.out"}},{a:.3f});')
        tl.append(f'tl.from("#{pid} .q, #{pid} .opt, #{pid} .hint",{{opacity:0,x:-10,duration:.2,stagger:.1,ease:"steps(4)"}},{a+0.25:.3f});')
    if sc.get("endcard"):
        eid = sc["id"] + "e"
        els.append(f'<div class="clip endcard" id="{eid}" data-start="{s0:.3f}" data-duration="{dur:.3f}" data-track-index="4">'
                   f'<img src="assets/lg_subscribe_badge.png" alt="LG Subscribe"><div class="pm">// PM</div><div class="nm">NAJAA</div>'
                   f'<div class="ln">&gt; untuk info lebih lanjut<span class="cur">_</span></div></div>')
        tl.append(f'tl.from("#{eid}",{{opacity:0,duration:.3,ease:"steps(5)"}},{s0:.3f});')
        tl.append(f'tl.from("#{eid} .nm",{{opacity:0,letterSpacing:"60px",duration:.6,ease:"power3.out"}},{s0+0.2:.3f});'.replace('letterSpacing:"60px",', 'scaleX:1.4,'))
        tl.append(f'tl.from("#{eid} .pm, #{eid} .ln",{{clipPath:"inset(0% 100% 0% 0%)",duration:.5,stagger:.15,ease:"steps(12)"}},{s0+0.3:.3f});')
        tl.append(f'tl.to("#logo",{{opacity:0,duration:.2}},{s0:.3f});')

# Lapisan HUD tetap: penjuru, garis imbasan halus, vignette
els.append(f'<div class="clip grade" id="grade" data-start="0" data-duration="{TOTAL:.3f}" data-track-index="1"></div>')
els.append(f'<div class="clip hud" id="hud" data-start="0" data-duration="{TOTAL:.3f}" data-track-index="9">'
           f'<i class="c tl"></i><i class="c tr"></i><i class="c bl"></i><i class="c br"></i><div class="rec">● REC</div></div>')
tl.append('tl.from("#hud .c",{scale:1.6,opacity:0,duration:.5,stagger:.06,ease:"power3.out"},0.1);')
tl.append(f'tl.to("#hud .rec",{{opacity:.2,duration:.5,yoyo:true,repeat:{int(TOTAL/0.5)},ease:"steps(1)"}},0.6);')
els.append(f'<div class="clip logo" id="logo" data-start="0" data-duration="{TOTAL:.3f}" data-track-index="8"><img src="assets/lg_subscribe_badge.png" alt="LG Subscribe"></div>')
tl.append('tl.from("#logo img",{opacity:0,duration:.4,ease:"steps(6)"},0.2);')

json.dump([dict(id=i, name=n, start=round(s, 3), dur=d) for i, n, s, d in marks], open("scenes.json", "w"), indent=1, ensure_ascii=False)
json.dump([dict(t=round(c, 3), type=x) for c, x in cuts], open("cuts.json", "w"), indent=1)
vids = [e for e in els if e.startswith("<video")]; rest = [e for e in els if not e.startswith("<video")]
page = f"""<!doctype html>
<html><head><meta charset="utf-8">
<style>
  @font-face {{ font-family:"NJ Tech"; src:url("assets/fonts/InterDisplay-Bold.otf"); font-weight:700; }}
  @font-face {{ font-family:"NJ Tech"; src:url("assets/fonts/InterDisplay-Black.otf"); font-weight:900; }}
  @font-face {{ font-family:"NJ Mono"; src:url("assets/fonts/JetBrainsMono-Regular.ttf"); font-weight:400; }}
  @font-face {{ font-family:"NJ Mono"; src:url("assets/fonts/JetBrainsMono-Bold.ttf"); font-weight:700; }}
  :root {{ --bg:{BG}; --cyan:{CYAN}; --blue:{BLUE}; --mag:{MAG}; }}
  html,body {{ margin:0; background:#000; }}
  #root {{ position:relative; width:1080px; height:1920px; overflow:hidden; background:var(--bg); font-family:"NJ Tech",sans-serif; }}
  #stage {{ position:absolute; inset:0; }}
  .clip {{ position:absolute; }}
  .shot {{ left:0; top:0; width:1080px; height:1920px; object-fit:cover; transform-origin:50% 50%; filter:brightness(.72) contrast(1.18) saturate(.85); }}
  .grade {{ inset:0; z-index:50; pointer-events:none;
           background:
             repeating-linear-gradient(0deg,rgba(0,229,255,.05) 0 2px,transparent 2px 5px),
             radial-gradient(ellipse 80% 65% at 50% 48%,rgba(0,0,0,0) 45%,rgba(2,6,20,.75) 100%),
             linear-gradient(0deg,rgba(20,60,140,.22),rgba(20,60,140,.22)); mix-blend-mode:normal; }}
  .scanline {{ left:0; right:0; top:-6px; height:6px; z-index:62; background:var(--cyan); box-shadow:0 0 30px 10px rgba(0,229,255,.7); }}
  .hud {{ inset:0; z-index:58; pointer-events:none; }}
  .c {{ position:absolute; width:56px; height:56px; border-color:var(--cyan); border-style:solid; border-width:0; }}
  .hud .c.tl {{ left:36px; top:120px; border-top-width:4px; border-left-width:4px; }} .hud .c.tr {{ right:36px; top:120px; border-top-width:4px; border-right-width:4px; }}
  .hud .c.bl {{ left:36px; bottom:90px; border-bottom-width:4px; border-left-width:4px; }} .hud .c.br {{ right:36px; bottom:90px; border-bottom-width:4px; border-right-width:4px; }}
  .hud .rec {{ position:absolute; right:110px; top:132px; font-family:"NJ Mono"; font-weight:700; font-size:26px; color:var(--mag); letter-spacing:2px; }}
  .logo {{ left:0; right:0; top:180px; z-index:80; display:flex; justify-content:center; }}
  .logo img {{ height:56px; filter:drop-shadow(0 0 16px rgba(255,45,149,.45)); }}
  .hudcode {{ left:70px; bottom:110px; z-index:59; font-family:"NJ Mono"; font-size:24px; letter-spacing:3px; color:rgba(0,229,255,.8); }}
  .cap {{ left:70px; right:130px; top:1300px; z-index:70; text-align:center; font-weight:900; font-size:68px; line-height:1.15; color:#fff;
          text-shadow:0 0 10px rgba(0,229,255,.25), 0 4px 18px rgba(0,0,0,.8); letter-spacing:-.5px; }}
  .cap .w {{ display:inline-block; margin:0 8px; }}
  .title {{ left:70px; top:300px; z-index:70; }}
  .title .pre {{ font-family:"NJ Mono"; font-size:28px; letter-spacing:4px; color:var(--cyan); }}
  .title .t1 {{ font-weight:900; font-size:150px; line-height:1; color:#fff; letter-spacing:-4px; text-shadow:0 0 24px rgba(0,229,255,.7), 3px 0 0 rgba(255,45,149,.6), -3px 0 0 rgba(0,229,255,.6); }}
  .title .t2 {{ font-family:"NJ Mono"; font-weight:700; font-size:50px; color:var(--cyan); letter-spacing:4px; text-shadow:0 0 16px rgba(0,229,255,.8); }}
  .badge {{ left:70px; top:300px; z-index:70; padding:20px 36px 24px; background:rgba(2,10,24,.72); border:2px solid rgba(0,229,255,.55);
           box-shadow:0 0 30px rgba(0,229,255,.25), inset 0 0 30px rgba(0,229,255,.12); }}
  .badge .c, .illus .c, .poll .c {{ width:26px; height:26px; border-color:var(--cyan); }}
  .badge .c.tl, .illus .c.tl, .poll .c.tl {{ left:-8px; top:-8px; border-top-width:5px; border-left-width:5px; }}
  .badge .c.tr, .illus .c.tr, .poll .c.tr {{ right:-8px; top:-8px; border-top-width:5px; border-right-width:5px; }}
  .badge .c.bl, .illus .c.bl, .poll .c.bl {{ left:-8px; bottom:-8px; border-bottom-width:5px; border-left-width:5px; }}
  .badge .c.br, .illus .c.br, .poll .c.br {{ right:-8px; bottom:-8px; border-bottom-width:5px; border-right-width:5px; }}
  .badge .code {{ font-family:"NJ Mono"; font-weight:700; font-size:28px; letter-spacing:5px; color:var(--cyan); }}
  .badge .lbl {{ font-weight:900; font-size:62px; color:#fff; letter-spacing:-1px; line-height:1.05; text-shadow:0 0 18px rgba(0,229,255,.45); }}
  .subchip {{ left:70px; top:500px; z-index:70; font-family:"NJ Mono"; font-weight:700; font-size:32px; color:var(--cyan); letter-spacing:2px; text-shadow:0 0 12px rgba(0,229,255,.8);
             background:rgba(2,10,24,.6); padding:8px 16px; }}
  .illus {{ left:70px; right:70px; top:500px; height:760px; z-index:68; }}
  .illus .card {{ position:absolute; inset:0; border:2px solid rgba(0,229,255,.6); box-shadow:0 0 40px rgba(0,229,255,.25);
                 background:linear-gradient(rgba(0,229,255,.10) 1px,transparent 1px) 0 0/48px 48px,linear-gradient(90deg,rgba(0,229,255,.10) 1px,transparent 1px) 0 0/48px 48px,
                            radial-gradient(ellipse at 50% 45%,#0b1f3a,#04070f 75%); }}
  .illus .stk {{ position:absolute; left:337px; top:40px; height:590px; opacity:0; filter:drop-shadow(0 0 22px rgba(0,229,255,.35)); }}
  .illus .sid {{ position:absolute; left:30px; top:90px; width:880px; opacity:0; filter:drop-shadow(0 0 22px rgba(0,229,255,.35)); }}
  .illus .ring {{ position:absolute; width:140px; height:140px; border-radius:50%; border:4px solid var(--cyan); box-shadow:0 0 24px rgba(0,229,255,.9); opacity:0; z-index:3; }}
  .illus .r1 {{ left:397px; top:256px; }} .illus .r2 {{ left:399px; top:262px; }}
  .illus .sweep {{ position:absolute; left:0; right:0; top:0; height:4px; background:var(--cyan); box-shadow:0 0 24px 8px rgba(0,229,255,.6); opacity:0; z-index:4; }}
  .illus .lab {{ position:absolute; left:0; right:0; bottom:34px; text-align:center; font-family:"NJ Mono"; font-weight:700; font-size:34px; letter-spacing:3px; color:var(--cyan); text-shadow:0 0 12px rgba(0,229,255,.8); }}
  .illus .note {{ position:absolute; right:20px; top:14px; font-family:"NJ Mono"; font-size:18px; letter-spacing:3px; color:rgba(0,229,255,.5); }}
  .ctachip {{ left:0; right:0; margin:0 auto; width:max-content; top:330px; z-index:72; font-family:"NJ Mono"; font-weight:700; font-size:50px; color:var(--cyan); letter-spacing:2px;
             padding:16px 30px; background:rgba(2,10,24,.75); border:2px solid var(--cyan); box-shadow:0 0 30px rgba(0,229,255,.45); text-shadow:0 0 12px rgba(0,229,255,.8); }}
  .poll {{ left:120px; right:120px; top:290px; z-index:72; padding:30px 36px 34px; background:rgba(2,10,24,.8); border:2px solid rgba(0,229,255,.55); box-shadow:0 0 30px rgba(0,229,255,.25); }}
  .poll .q {{ font-weight:900; font-size:50px; color:#fff; margin-bottom:14px; text-shadow:0 0 16px rgba(0,229,255,.5); }}
  .poll .opt {{ font-family:"NJ Mono"; font-weight:700; font-size:36px; color:#dff; padding:8px 0; display:flex; gap:20px; }}
  .poll .opt .n {{ color:var(--cyan); }}
  .poll .hint {{ margin-top:12px; font-family:"NJ Mono"; font-weight:700; font-size:28px; color:var(--mag); letter-spacing:2px; }}
  .cur {{ display:inline-block; }}
  .endcard {{ inset:0; z-index:78; display:flex; flex-direction:column; align-items:center; justify-content:center; padding-bottom:120px;
             background:linear-gradient(rgba(0,229,255,.08) 1px,transparent 1px) 0 0/60px 60px,linear-gradient(90deg,rgba(0,229,255,.08) 1px,transparent 1px) 0 0/60px 60px,
                        radial-gradient(ellipse at 50% 45%,#0b1f3a,#03050b 75%); }}
  .endcard img {{ height:70px; margin-bottom:56px; filter:drop-shadow(0 0 18px rgba(255,45,149,.5)); }}
  .endcard .pm {{ font-family:"NJ Mono"; font-weight:700; font-size:40px; letter-spacing:10px; color:var(--cyan); }}
  .endcard .nm {{ font-weight:900; font-size:210px; letter-spacing:-6px; color:#fff; line-height:1; text-shadow:0 0 30px rgba(0,229,255,.8), 4px 0 0 rgba(255,45,149,.55), -4px 0 0 rgba(0,229,255,.55); }}
  .endcard .ln {{ margin-top:26px; font-family:"NJ Mono"; font-weight:700; font-size:36px; color:#cfe; letter-spacing:2px; }}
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
print(f"index.html (darktech): {len(shots)} shot, {len(cuts)} potongan, durasi {TOTAL:.2f} s")
