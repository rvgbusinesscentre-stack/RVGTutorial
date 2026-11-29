import glob, re, textwrap
from PIL import Image, ImageDraw, ImageFont
F = "/usr/share/fonts/opentype/inter/InterDisplay-"
fb, fr = ImageFont.truetype(F+"Black.otf", 34), ImageFont.truetype(F+"SemiBold.otf" if False else F+"Bold.otf", 24)
# (no, scene, masa, dialog, nota)
NOTES = [
 ("0","Pembukaan","0.0–0.8","Ejap…","Logo LG Subscribe muncul dengan wipe + kilauan emas; footage fokus dari blur."),
 ("1","S1 Hook","0.0–2.95","Ejap, korang tengah cari peti ais baru? Janganlah scroll dulu.","Tajuk merah 'PETI AIS BARU?' masuk dari kiri (0.15 s). Sari kata pop."),
 ("2","S2 Banyak model","2.95–5.90","Di LG ni macam-macam model yang korang boleh pilih.","Tajuk 'MACAM-MACAM MODEL' masuk pada 'macam'."),
 ("3","S3 2 pintu (a)","5.90–6.95","Nak peti ais dua pintu?","Penyampai sentuh peti 2 pintu. Transition: whip pan."),
 ("4","S3 2 pintu (b)","6.95–8.40","(sambungan dialog)","Potong ke B-roll 9552 (peti 2 pintu terbuka). Chip kuning '2 PINTU'."),
 ("5","S4 French Door (a)","8.40–9.30","French Door.","Penyampai buka peti 4 pintu. Chip 'FRENCH DOOR'."),
 ("6","S4 French Door (b)","9.30–10.80","—","B-roll 9550 (French Door terbuka penuh)."),
 ("7","S5 Design premium","10.80–14.05","Ataupun design lebih premium. Semua kita ada.","Chip 'DESIGN PREMIUM'. Penyampai depan peti panel kaca."),
 ("8","S6 VO (a)","14.05–15.85","Design membuat nampak eksklusif…","Suara klip 9537 + B-roll 9556. Transition: slide."),
 ("9","S6 VO (b)","15.85–17.35","…ruang simpanan pun boleh dipilih…","B-roll 9554 close-up dispenser ThinQ."),
 ("10","S6 VO (c)","17.35–19.05","…ikut keperluan keluarga. Nak simpan…","B-roll 9553 side-by-side. Chip 'IKUT KEPERLUAN KELUARGA' pada 'keperluan'."),
 ("11","S6 VO (d)","19.05–20.85","…barang dapur banyak pun lebih mudah.","B-roll 9557 French Door berisi."),
 ("12","S7 Bayaran","20.85–24.90","Lagi best, tak semestinya korang perlu keluarkan duit ribuan ringgit sekaligus.","Tajuk 'TAK PERLU BAYAR SEKALIGUS' pada 'tak semestinya'."),
 ("13","S8 Ansuran (a)","24.90–29.20","Sebab dengan LG Subscribe ni korang boleh miliki peti ais idaman korang…","Label putih 'dengan LG Subscribe'."),
 ("14","S8 Ansuran (b)","29.20–30.75","…ni secara ansuran sahaja.","Label diganti tajuk 'ANSURAN BULANAN' pada 'ansuran'."),
 ("15","S9 CTA (a)","30.75–33.90","Nak tahu berapa bayaran bulanan untuk peti ais pilihan korang?","Visual klip 9547 (pan peti ais) dengan suara asal."),
 ("16","S9 CTA (b)","33.90–38.10","PM Najaa sekarang, kita survei sama-sama ikut bajet keperluan rumah korang.","Tajuk 'PM NAJAA SEKARANG' pada 'PM'."),
 ("17","S9 CTA (c)","38.10–41.10","Jangan tunggu peti ais lama rosak, baru nak cari.","Pan diteruskan."),
 ("18","S10 End card","41.10–44.00","(senyap)","Logo membesar ke tengah, NAJAA emas berkilau, footage turun."),
]
frames = sorted(glob.glob("storyboard_v2/raw/frame-*.png"), key=lambda p:int(re.search(r"frame-(\d+)",p).group(1)))
assert len(frames)==len(NOTES), len(frames)
TW, TH, PAD = 360, 640, 230
cards=[]
for (no,sc,t,dlg,note),p in zip(NOTES,frames):
    im = Image.open(p).convert("RGB").resize((TW,TH))
    c = Image.new("RGB",(TW,TH+PAD),"white"); c.paste(im,(0,0)); d=ImageDraw.Draw(c)
    d.rectangle([0,0,76,50],fill="#C8102E"); d.text((10,5),no,font=fb,fill="white")
    d.text((8,TH+6),f"{sc} · {t} s",font=fr,fill="#C8102E")
    y=TH+38
    for line in textwrap.wrap("“"+dlg+"”",29)[:3]: d.text((8,y),line,font=fr,fill="#111"); y+=27
    for line in textwrap.wrap(note,29)[:3]: d.text((8,y),line,font=fr,fill="#555"); y+=27
    c.save(f"storyboard_v2/frame_{int(no):02d}.jpg",quality=90); cards.append(c)
import math
for si in range(math.ceil(len(cards)/6)):
    part = cards[si*6:(si+1)*6]; cols=3
    sheet = Image.new("RGB",(cols*TW+(cols+1)*16, 2*(TH+PAD)+3*16+70),"#eee"); d=ImageDraw.Draw(sheet)
    d.text((16,16),f"Storyboard v2 · ALL FRIDGE PRODUCT · {si+1}/{math.ceil(len(cards)/6)} · masa anggaran",font=fr,fill="#111")
    for i,c in enumerate(part): sheet.paste(c,(16+(i%cols)*(TW+16), 70+16+(i//cols)*(TH+PAD+16)))
    sheet.save(f"storyboard_v2/storyboard_v2_helaian{si+1}.jpg",quality=90)
print("ok")
