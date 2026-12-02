
# ================= Konfigurasi FX: washer & dryer (gaya callout) =================
def AUDIO_SRC(f): return f.replace(".mp4", "_vo.wav")
ENDLINE = "Tekan button biru dekat bawah 👇"
HL = {"empat", "pilihan", "front", "load", "stacking", "sebelah", "menyebelah", "kegemaran", "top", "2", "in", "1",
      "keringkan", "praktikal", "washtower", "menegak", "panel", "kemas", "premium", "team", "button", "biru", "najaa", "subscribe"}
FOUR = [("washer", "Front Load Asing"), ("topload", "Top Load"), ("twoin1", "Washer Dryer 2 in 1"), ("tower", "WashTower")]
FX = {
    "s01": [dict(k="emoji", at="w:tahu", until="w:empat", e="🤔", pos=(780, 520), size=150),
            dict(k="cards", at="w:empat", y=400, items=FOUR, num=True, size=200, stagger=.12),
            dict(k="logopulse", at="w:subscribe", sfx=False)],
    "s02": [dict(k="callout", at="w:pertama", until="w:washer", txt="01 FRONT LOAD ASING", box=(70, 380), to=(585, 1000)),
            dict(k="cards", at="w:washer", until="w:secara", y=420, items=[("washer", "Washer"), ("dryer", "Dryer")], plus=True, size=250),
            dict(k="img", at="w:secara", until="w:sebelah", src="ref_stack.png", lbl="STACKING"),
            dict(k="img", at="w:sebelah", src="ref_side.png", cls="side", lbl="SEBELAH MENYEBELAH")],
    "s03": [dict(k="callout", at="w:kedua", until="w:kegemaran", txt="02 TOP LOAD", box=(70, 380), to=(560, 900)),
            dict(k="callout", at="w:kegemaran", txt="KEGEMARAN MAK-MAK ❤️", box=(60, 380), to=(560, 900))],
    "s04": [dict(k="callout", at="w:ketiga", until="w:satu", txt="03 WASHER DRYER 2 IN 1", box=(60, 380), to=(680, 1080)),
            dict(k="vs", at="w:satu", until="w:memang", y=420, no="2 Mesin", yes="1 Mesin: Basuh + Kering", yes_at="w:keringkan"),
            dict(k="headline", at="w:memang", y=380, lines=("Memang", "PRAKTIKAL 👍"))],
    "s05": [dict(k="callout", at="w:washtower", until="w:dengan", txt="04 WASHTOWER", box=(540, 380), to=(330, 1050)),
            dict(k="emoji", at="w:menegak", until="w:dengan", e="⬆️", pos=(820, 720), size=130, move="bounce"),
            dict(k="callout", at="w:panel", until="w:nampak", txt="PANEL KAWALAN DI TENGAH", box=(60, 380), to=(560, 1320)),
            dict(k="emoji", at="w:panel", until="w:nampak", e="👉", pos=(20, 1240), size=150, sfx=False),
            dict(k="headline", at="w:nampak", y=380, lines=("Lebih kemas &", "PREMIUM ✨"))],
    "s06": [dict(k="cards", at="w:team", y=400, items=FOUR, num=True, size=200, stagger=.1),
            dict(k="emoji", at="w:mana", e="🤔", pos=(830, 760), size=140)],
    "s07": [dict(k="headline", at="w:button", until="w:ataupun", y=380, lines=("Tekan button", "BIRU 👇")),
            dict(k="emoji", at="w:button", until="w:ataupun", e="👇", pos=(470, 1600), size=140, move="bounce", sfx=False),
            dict(k="phone", at="w:ataupun", left=50, msgs=("Nak tahu info lebih lanjut 🙋‍♀️", "PM Najaa sekarang 👍"))],
}
