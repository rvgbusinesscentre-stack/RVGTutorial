"""Jana index.html untuk video "4 Pilihan Washer & Dryer" — gaya FRESH & BERSIH.

Sumber masa tunggal: timing_words.json (perkataan, disahkan ikut skrip) dan
timing_silence.json (senyap sebenar). Video dibisukan; dialog daripada <audio>
yang dipotong pada sempadan yang sama dengan video.
"""
import json, html

W = json.load(open("timing_words.json"))
SIL = json.load(open("timing_silence.json"))

NAVY, BLUE, SKY = "#0D2B4E", "#1E88E5", "#4FC3F7"
MIN_SIL = 0.35        # hanya jeda >= ini dibuang (rentak semula jadi)
PRE, POST = 0.08, 0.12
TAIL, XF = 0.45, 0.45 # shot keluar dipanjangkan; durasi transition antara scene

# vis: (anchor, sumber). sumber "sync" atau (fail, media_start | "match"[, "cut"]).
# "match" = media selari dengan suara; "cut" = potongan framing tanpa transition.
SCENES = [
    dict(id="s01", name="Hook: 4 pilihan", dlg=("w9626", "9626", 0.0, 4.45), vis=[(0, "sync")],
         title=("w:empat", "4 PILIHAN", "WASHER & DRYER"), tail=0.1),
    dict(id="s02", name="01 Front load asing", dlg=("w9609", "9609", 0.0, 9.3),
         vis=[(0, "sync"), ("w:sesuai", ("w9609_dryer", "match", "cut")), ("w:secara", ("w9609_washer", "match", "cut"))],
         badge=("w:pertama", "01", "FRONT LOAD ASING"), tail=0.1),
    dict(id="s03", name="02 Top load", dlg=("w9644", "9644", 0.0, 5.05), vis=[(0, "sync")],
         badge=("w:kedua", "02", "TOP LOAD"), tail=0.15, denoise=True),
    dict(id="s04", name="03 Washer dryer 2 in 1", dlg=("w9615", "9615", 0.0, 9.3),
         vis=[(0, "sync"), ("w:satu", ("w9615_door", "match", "cut")), ("w:tak", ("w9615_panel", "match", "cut"))],
         badge=("w:ketiga", "03", "WASHER DRYER 2 IN 1"), sub=("w:basuh", "BASUH + KERING DALAM 1 MESIN"), tail=0.1),
    dict(id="s05", name="04 WashTower", dlg=("w9616", "9616", 0.0, 11.12),
         vis=[(0, "sync"), ("w:dengan", ("w9616_panel", "match", "cut")), ("w:nampak", ("w9616", "match", "cut"))],
         badge=("w:washtower", "04", "WASHTOWER"), tail=0.12),
    dict(id="s06", name="Team mana satu", dlg=("w9617", "9617", 0.0, 1.96), vis=[(0, "sync")], poll=True, tail=1.4),
    dict(id="s07", name="CTA PM Najaa", dlg=("w9625", "9625", 0.0, 4.1), vis=[(0, "sync")],
         chip=("w:pm", "PM NAJAA SEKARANG"), tail=0.15),
    dict(id="s08", name="End card", dlg=None, dur=2.6, vis=[(0, ("w9616", 1.0))], endcard=True),
]
XTYPES = ["bubble", "wipeL", "slide", "wipeUp", "bubble", "slide", "wipeL"]
POLL = [("01", "FRONT LOAD ASING"), ("02", "TOP LOAD"), ("03", "2 IN 1"), ("04", "WASHTOWER")]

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

els, tl, cuts = [], [], []
def sfx(id_, f, at, vol, d=0.6):
    els.append(f'<audio class="clip" id="{id_}" src="assets/{f}" data-start="{max(at,0):.3f}" data-duration="{d}" data-volume="{vol}" data-track-index="7"></audio>')

# ---- Shot + transition ----------------------------------------------------------
xi = 0
for i, sh in enumerate(shots):
    last = i == len(shots) - 1
    d = sh["d"] + (0 if last else TAIL)
    vid = f"v{i:02d}"
    els.append(f'<video class="clip shot" id="{vid}" src="assets/{sh["f"]}.mp4" muted playsinline style="z-index:{i+1}" '
               f'data-start="{sh["st"]:.3f}" data-duration="{d:.3f}" data-media-start="{sh["ms"]:.3f}" data-track-index="0"></video>')
    a, b = (1.0, 1.06) if i % 2 == 0 else (1.06, 1.0)     # zoom perlahan
    tl.append(f'tl.fromTo("#{vid}",{{scale:{a}}},{{scale:{b},duration:{d:.3f},ease:"none"}},{sh["st"]:.3f});')
    if i == 0:
        tl.append(f'tl.fromTo("#{vid}",{{opacity:0}},{{opacity:1,duration:.4}},0);'); continue
    c = sh["st"]; prev = shots[i - 1]
    if prev["f"] == sh["f"] and sh["sync"] and prev["sync"]:          # jump cut dalam klip
        tl.append(f'tl.fromTo("#{vid}",{{opacity:0}},{{opacity:1,duration:.12,ease:"none"}},{c:.3f});')
        cuts.append((c, "softcut")); continue
    if sh.get("cut") or (prev["sc"] == sh["sc"] and not sh["sync"] and prev.get("cut") is not None):
        tl.append(f'tl.fromTo("#{vid}",{{opacity:0}},{{opacity:1,duration:.18,ease:"none"}},{c:.3f});')   # tukar framing
        cuts.append((c, "reframe")); continue
    x = XTYPES[xi % len(XTYPES)]; xi += 1; cuts.append((c, x))
    if x == "bubble":
        tl.append(f'tl.fromTo("#{vid}",{{clipPath:"circle(0% at 50% 100%)"}},{{clipPath:"circle(150% at 50% 100%)",duration:{XF+0.1},ease:"power2.inOut"}},{c:.3f});')
    elif x == "wipeL":
        tl.append(f'tl.fromTo("#{vid}",{{clipPath:"inset(0% 0% 0% 100% round 0px)"}},{{clipPath:"inset(0% 0% 0% 0% round 0px)",duration:{XF},ease:"power2.inOut"}},{c:.3f});')
    elif x == "wipeUp":
        tl.append(f'tl.fromTo("#{vid}",{{clipPath:"inset(100% 0% 0% 0%)"}},{{clipPath:"inset(0% 0% 0% 0%)",duration:{XF},ease:"power2.inOut"}},{c:.3f});')
    elif x == "slide":
        tl.append(f'tl.fromTo("#{vid}",{{xPercent:100}},{{xPercent:0,duration:{XF},ease:"power3.inOut"}},{c:.3f});')
        tl.append(f'tl.to("#v{i-1:02d}",{{xPercent:-30,duration:{XF},ease:"power3.inOut"}},{c:.3f});')
    sfx(f"sx{i:02d}", "swish.wav", c - 0.12, 0.14, 0.6)

# ---- Audio dialog ---------------------------------------------------------------
for au in audios:
    els.append(f'<audio class="clip" id="{au["id"]}" src="assets/{au["f"].replace(".mp4", "_vo.wav")}" '
               f'data-start="{au["st"]:.3f}" data-duration="{au["d"]:.3f}" data-media-start="{au["ms"]:.3f}" data-volume="1" data-track-index="5"></audio>')

# ---- Sari kata, lencana, tajuk, poll, CTA, end card -----------------------------
for sc in SCENES:
    s0, dur, A = sc["s0"], sc["dur"], sc["anchor"]; end = s0 + dur
    groups = chunks(sc["words"])
    for gi, g in enumerate(groups):
        cid = f'{sc["id"]}c{gi}'
        a = g[0]["rs"]; b = min(g[-1]["re"] + 0.2, end)
        if gi + 1 < len(groups): b = min(b, groups[gi + 1][0]["rs"])
        spans = "".join(f'<span class="w" id="{cid}w{j}">{html.escape(w["w"].rstrip(",.").upper())}</span>' for j, w in enumerate(g))
        els.append(f'<div class="clip cap" id="{cid}" data-start="{a:.3f}" data-duration="{max(b-a,0.1):.3f}" data-track-index="2"><div class="pill">{spans}</div></div>')
        tl.append(f'tl.fromTo("#{cid} .pill",{{opacity:0,y:14,scale:.96}},{{opacity:1,y:0,scale:1,duration:.22,ease:"power2.out"}},{a:.3f});')
        for j, w in enumerate(g):
            tl.append(f'tl.to("#{cid}w{j}",{{color:"{BLUE}",duration:.08}},{w["rs"]:.3f});')
            nxt = g[j + 1]["rs"] if j + 1 < len(g) else None
            if nxt: tl.append(f'tl.to("#{cid}w{j}",{{color:"{NAVY}",duration:.1}},{nxt:.3f});')
    if "title" in sc:
        an, l1, l2 = sc["title"]; a = A(an); tid = sc["id"] + "t"
        els.append(f'<div class="clip title" id="{tid}" data-start="{a:.3f}" data-duration="{end-a:.3f}" data-track-index="3">'
                   f'<div class="t1">{html.escape(l1)}</div><div class="t2">{html.escape(l2)}</div></div>')
        tl.append(f'tl.from("#{tid} .t1",{{y:40,opacity:0,scale:.9,duration:.5,ease:"back.out(1.6)"}},{a:.3f});')
        tl.append(f'tl.from("#{tid} .t2",{{clipPath:"inset(0% 100% 0% 0% round 40px)",duration:.5,ease:"power2.out"}},{a+0.25:.3f});')
        sfx(f"{tid}sx", "pop.wav", a, 0.25, 0.4)
    if "badge" in sc:
        an, num, txt = sc["badge"]; a = A(an); bid = sc["id"] + "b"
        els.append(f'<div class="clip badge" id="{bid}" data-start="{a:.3f}" data-duration="{end-a:.3f}" data-track-index="3">'
                   f'<div class="num">{num}</div><div class="lbl">{html.escape(txt)}</div></div>')
        tl.append(f'tl.from("#{bid} .num",{{scale:0,rotation:-90,duration:.45,ease:"back.out(1.8)"}},{a:.3f});')
        tl.append(f'tl.from("#{bid} .lbl",{{clipPath:"inset(0% 100% 0% 0% round 40px)",x:-20,duration:.45,ease:"power2.out"}},{a+0.15:.3f});')
        sfx(f"{bid}sx", "pop.wav", a, 0.22, 0.4)
    if "sub" in sc:
        an, txt = sc["sub"]; a = A(an); sid = sc["id"] + "s"
        els.append(f'<div class="clip subchip" id="{sid}" data-start="{a:.3f}" data-duration="{end-a:.3f}" data-track-index="3">{html.escape(txt)}</div>')
        tl.append(f'tl.from("#{sid}",{{y:-16,opacity:0,duration:.4,ease:"power2.out"}},{a:.3f});')
    if "chip" in sc:
        an, txt = sc["chip"]; a = A(an); cid = sc["id"] + "k"
        els.append(f'<div class="clip ctachip" id="{cid}" data-start="{a:.3f}" data-duration="{end-a:.3f}" data-track-index="3">{html.escape(txt)}</div>')
        tl.append(f'tl.from("#{cid}",{{y:30,opacity:0,scale:.9,duration:.45,ease:"back.out(1.6)"}},{a:.3f});')
        sfx(f"{cid}sx", "pop.wav", a, 0.22, 0.4)
    if sc.get("poll"):
        pid = sc["id"] + "p"; a = s0 + 0.15
        rows = "".join(f'<div class="opt"><span class="n">{n}</span>{html.escape(x)}</div>' for n, x in POLL)
        els.append(f'<div class="clip poll" id="{pid}" data-start="{a:.3f}" data-duration="{end-a:.3f}" data-track-index="3">'
                   f'<div class="q">TEAM MANA SATU?</div>{rows}<div class="hint">Komen 1, 2, 3 atau 4 👇</div></div>')
        tl.append(f'tl.from("#{pid} .q",{{y:-20,opacity:0,duration:.4,ease:"power2.out"}},{a:.3f});')
        tl.append(f'tl.from("#{pid} .opt",{{x:-60,opacity:0,duration:.4,stagger:.12,ease:"power2.out"}},{a+0.2:.3f});')
        tl.append(f'tl.from("#{pid} .hint",{{opacity:0,duration:.4}},{a+0.9:.3f});')
        for k in range(4): sfx(f"{pid}sx{k}", "pop.wav", a + 0.2 + k * 0.12, 0.12, 0.4)
    if sc.get("endcard"):
        eid = sc["id"] + "e"
        els.append(f'<div class="clip endcard" id="{eid}" data-start="{s0:.3f}" data-duration="{dur:.3f}" data-track-index="4">'
                   f'<div class="card"><img src="assets/lg_subscribe_badge.png" alt="LG Subscribe">'
                   f'<div class="pm">PM</div><div class="nm">NAJAA</div><div class="ln">untuk info lebih lanjut</div></div></div>')
        tl.append(f'tl.from("#{eid}",{{opacity:0,duration:.4}},{s0:.3f});')
        tl.append(f'tl.from("#{eid} .card",{{y:60,scale:.92,opacity:0,duration:.6,ease:"back.out(1.4)"}},{s0+0.1:.3f});')
        tl.append(f'tl.from("#{eid} .nm",{{scale:.6,opacity:0,duration:.5,ease:"back.out(2)"}},{s0+0.4:.3f});')
        sfx("ecsx", "pop.wav", s0 + 0.4, 0.25, 0.4)
        tl.append(f'tl.to("#logo",{{opacity:0,duration:.3}},{s0:.3f});')

# ---- Gelembung terapung (lapisan tetap, deterministik) ---------------------------
import random
rnd = random.Random(7)
for k in range(14):
    size = rnd.randint(22, 78); x = rnd.choice([rnd.randint(20, 160), rnd.randint(900, 1040)])
    dur_b = rnd.uniform(7, 12); off = rnd.uniform(0, dur_b); bid = f"bb{k:02d}"
    els.append(f'<div class="clip bubble" id="{bid}" data-start="0" data-duration="{TOTAL:.3f}" data-track-index="9" '
               f'style="left:{x}px;top:0;width:{size}px;height:{size}px"></div>')
    p0 = off / dur_b; y0 = 2000 - p0 * 2150; first = dur_b - off      # mula di tengah laluan, tiada masa negatif
    reps = int(TOTAL / dur_b) + 1
    tl.append(f'tl.fromTo("#{bid}",{{y:{y0:.0f}}},{{y:-150,duration:{first:.2f},ease:"none"}},0);')
    tl.append(f'tl.fromTo("#{bid}",{{y:2000}},{{y:-150,duration:{dur_b:.2f},ease:"none",repeat:{reps},immediateRender:false}},{first:.2f});')
    sway = rnd.choice([-1, 1]) * rnd.randint(15, 40)
    tl.append(f'tl.fromTo("#{bid}",{{x:0}},{{x:{sway},duration:{dur_b/2:.2f},ease:"sine.inOut",yoyo:true,repeat:{reps*2+2}}},0);')

els.append(f'<div class="clip grade" id="grade" data-start="0" data-duration="{TOTAL:.3f}" data-track-index="1"></div>')
els.append(f'<div class="clip logo" id="logo" data-start="0" data-duration="{TOTAL:.3f}" data-track-index="8"><img src="assets/lg_subscribe_badge.png" alt="LG Subscribe"></div>')
tl.append('tl.from("#logo img",{y:-30,opacity:0,duration:.6,ease:"back.out(1.6)"},0.1);')

json.dump([dict(id=i, name=n, start=round(s, 3), dur=d) for i, n, s, d in marks], open("scenes.json", "w"), indent=1, ensure_ascii=False)
json.dump([dict(t=round(c, 3), type=x) for c, x in cuts], open("cuts.json", "w"), indent=1)

vids = [e for e in els if e.startswith("<video")]; rest = [e for e in els if not e.startswith("<video")]
page = f"""<!doctype html>
<html><head><meta charset="utf-8">
<style>
  @font-face {{ font-family:"NJ Round"; src:url("assets/fonts/nunito-latin-700-normal.woff2") format("woff2"); font-weight:700; }}
  @font-face {{ font-family:"NJ Round"; src:url("assets/fonts/nunito-latin-800-normal.woff2") format("woff2"); font-weight:800; }}
  @font-face {{ font-family:"NJ Round"; src:url("assets/fonts/nunito-latin-900-normal.woff2") format("woff2"); font-weight:900; }}
  :root {{ --navy:{NAVY}; --blue:{BLUE}; --sky:{SKY}; }}
  html,body {{ margin:0; background:#fff; }}
  #root {{ position:relative; width:1080px; height:1920px; overflow:hidden; background:#EAF4FB; font-family:"NJ Round",sans-serif; }}
  #stage {{ position:absolute; inset:0; }}
  .clip {{ position:absolute; }}
  .shot {{ left:0; top:0; width:1080px; height:1920px; object-fit:cover; transform-origin:50% 50%;
          filter:brightness(1.05) saturate(1.05) contrast(1.02); }}
  /* Gred segar: sejuk & cerah, gelap lembut di atas/bawah untuk bacaan */
  .grade {{ inset:0; z-index:50; pointer-events:none;
           background:
             linear-gradient(180deg,rgba(13,43,78,.42) 0%,rgba(13,43,78,0) 22%,rgba(13,43,78,0) 62%,rgba(13,43,78,.38) 100%),
             linear-gradient(0deg,rgba(120,190,255,.07),rgba(120,190,255,.07)); }}
  .bubble {{ z-index:55; border-radius:50%; pointer-events:none;
            background:radial-gradient(circle at 32% 30%,rgba(255,255,255,.95) 0 10%,rgba(255,255,255,.18) 24%,rgba(180,225,255,.10) 60%,rgba(255,255,255,.55) 72%,rgba(255,255,255,0) 76%);
            opacity:.55; }}
  .logo {{ left:0; right:0; top:180px; z-index:80; display:flex; justify-content:center; }}
  .logo img {{ height:62px; filter:drop-shadow(0 6px 16px rgba(13,43,78,.35)); }}
  .cap {{ left:60px; right:120px; top:1300px; z-index:70; display:flex; justify-content:center; }}
  .cap .pill {{ background:rgba(255,255,255,.94); border-radius:30px; padding:14px 30px 18px; box-shadow:0 10px 30px rgba(13,43,78,.25);
               font-weight:900; font-size:62px; line-height:1.1; color:var(--navy); text-align:center; }}
  .cap .w {{ display:inline-block; margin:0 9px; }}
  .badge {{ left:60px; top:320px; z-index:70; display:flex; align-items:center; gap:18px; }}
  .badge .num {{ width:118px; height:118px; border-radius:50%; background:linear-gradient(145deg,var(--sky),var(--blue));
                color:#fff; font-weight:900; font-size:58px; display:flex; align-items:center; justify-content:center;
                box-shadow:0 10px 26px rgba(30,136,229,.45), inset 0 -6px 0 rgba(0,0,0,.08); border:5px solid #fff; }}
  .badge .lbl {{ background:#fff; color:var(--navy); font-weight:900; font-size:52px; padding:16px 34px 20px; border-radius:40px;
                box-shadow:0 10px 26px rgba(13,43,78,.25); white-space:nowrap; }}
  .subchip {{ left:196px; top:470px; z-index:70; background:var(--blue); color:#fff; font-weight:800; font-size:38px;
             padding:10px 26px 13px; border-radius:30px; box-shadow:0 8px 20px rgba(30,136,229,.4); }}
  .title {{ left:60px; right:120px; top:320px; z-index:70; display:flex; flex-direction:column; align-items:flex-start; gap:12px; }}
  .title .t1 {{ background:#fff; color:var(--navy); font-weight:900; font-size:118px; line-height:1; padding:18px 36px 24px; border-radius:36px;
               box-shadow:0 14px 34px rgba(13,43,78,.3); }}
  .title .t1::first-letter {{ color:var(--blue); }}
  .title .t2 {{ background:linear-gradient(90deg,var(--blue),var(--sky)); color:#fff; font-weight:900; font-size:60px; padding:12px 30px 16px; border-radius:40px;
               box-shadow:0 10px 24px rgba(30,136,229,.4); }}
  .poll {{ left:150px; right:150px; top:280px; z-index:72; display:flex; flex-direction:column; gap:12px; }}
  .poll .q {{ align-self:center; background:var(--blue); color:#fff; font-weight:900; font-size:54px; padding:12px 34px 16px; border-radius:40px;
             box-shadow:0 10px 26px rgba(30,136,229,.45); margin-bottom:6px; }}
  .poll .opt {{ background:rgba(255,255,255,.95); color:var(--navy); font-weight:900; font-size:40px; padding:9px 22px 12px 12px; border-radius:40px;
               display:flex; align-items:center; gap:18px; box-shadow:0 8px 22px rgba(13,43,78,.22); }}
  .poll .opt .n {{ width:56px; height:56px; border-radius:50%; background:var(--blue); color:#fff; display:flex; align-items:center; justify-content:center; font-size:32px; }}
  .poll .hint {{ align-self:center; color:#fff; font-weight:800; font-size:40px; text-shadow:0 3px 12px rgba(13,43,78,.6); }}
  .ctachip {{ left:0; right:0; margin:0 auto; width:max-content; top:340px; z-index:72; background:linear-gradient(90deg,var(--blue),var(--sky)); color:#fff;
             font-weight:900; font-size:64px; padding:16px 42px 20px; border-radius:46px; box-shadow:0 12px 30px rgba(30,136,229,.5); border:5px solid #fff; }}
  .endcard {{ inset:0; z-index:78; display:flex; align-items:center; justify-content:center;
             background:linear-gradient(180deg,rgba(234,244,251,.55),rgba(234,244,251,.75)); backdrop-filter:blur(10px); -webkit-backdrop-filter:blur(10px); }}
  .endcard .card {{ background:#fff; border-radius:48px; padding:56px 70px 60px; display:flex; flex-direction:column; align-items:center;
                   box-shadow:0 24px 60px rgba(13,43,78,.25); margin-bottom:120px; }}
  .endcard img {{ height:76px; margin-bottom:34px; }}
  .endcard .pm {{ color:var(--blue); font-weight:900; font-size:52px; letter-spacing:16px; margin-left:16px; }}
  .endcard .nm {{ color:var(--navy); font-weight:900; font-size:190px; line-height:.95; }}
  .endcard .ln {{ margin-top:18px; color:#fff; background:var(--blue); font-weight:800; font-size:42px; padding:10px 30px 14px; border-radius:30px; }}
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
print(f"index.html: {len(shots)} shot, {len(cuts)} potongan, durasi {TOTAL:.2f} s")
for i, n, s, d in marks: print(f"  {i} {s:6.2f}–{s+d:6.2f}  {n}")
print(cuts)
