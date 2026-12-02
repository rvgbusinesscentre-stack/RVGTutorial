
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
    "s10": [dict(k="emoji", at="w:berapa", e="🤔", pos=(120, 520), size=150),
            dict(k="phone", at="w:pm", until=("s11", "w:jangan"), msgs=("Nak tahu bayaran bulanan peti ais 🙋‍♀️", "PM Najaa, kita survey ikut bajet 👍"))],
    "s11": [dict(k="emoji", at="w:bajet", until="w:jangan", e="💰", pos=(120, 560), size=140),
            dict(k="headline", at="w:jangan", y=380, lines=("Jangan tunggu", "ROSAK ⚠️"))],
}
