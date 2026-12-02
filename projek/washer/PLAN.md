# Plan: Video 4 Pilihan Washer & Dryer (draf v1, menunggu kelulusan)

Sumber: folder Drive "washer dryer" (7 klip). Gaya: FRESH & BERSIH (putih, biru langit, perak; font bulat; label pil putih bergaris biru; gelembung; wipe/slide lembut). Logo LG Subscribe atas tengah. Muzik pop ceria (Epidemic Sound), ducking bawah suara.

| # | Klip | Dialog | Visual |
|---|---|---|---|
| 1 | 9626 | Korang nak tahu tak dekat LG Subscribe ni ada empat pilihan model untuk washer dan dryer | Hook + tajuk "4 PILIHAN" |
| 2 | 9609 | Yang pertama model front load washer dan dryer asing, sesuai untuk korang yang nak susun mesin basuh dan dryer secara stacking ataupun sebelah menyebelah | 01 FRONT LOAD ASING; 3 framing |
| 3 | 9644 | Yang kedua ni semestinya model kegemaran mak-mak kita iaitu top load washer | 02 TOP LOAD |
| 4 | 9615 | Yang ketiga ni pula, washer dryer 2 in 1. Satu mesin boleh basuh dan keringkan baju. Tak perlu nak pindahkan pakaian ke mesin lain. Memang praktikal | 03 WASHER DRYER 2 IN 1 |
| 5 | 9616 | Dan last sekali model LG WashTower, washer dan dryer dalam satu susunan menegak, dengan panel kawalan di bahagian tengah, nampak lebih kemas dan premium | 04 WASHTOWER |
| 6 | 9617 | Jadi korang team yang mana satu? | Soalan engagement |
| 7 | 9625 | Nak tahu info lebih lanjut, korang boleh tekan button biru dekat bawah ataupun PM Najaa sekarang | CTA + end card; buang hujung kabur |

Perlu disahkan: ejaan "stacking", "WashTower", "mak-mak"; audio 9644 kuat (−10.7 dB), mungkin muzik latar booth.

## Status
- Plan diluluskan 2026-12-02; storyboard v1 diluluskan ("ok storyboard").
- Muzik: "Can't Get Enough of the Weekend (Instrumental Version)" — Mindme, Epidemic Sound, recording 672b5ad0-97f4-36ad-9806-fd47c9440512, edit 48 s (`assets/muzik/ES_CantGetEnoughWeekend_48s.wav`). Lesen: saluran berdaftar dalam langganan Epidemic Sound pengguna.
- Export: `projek/washer/comp/finalize.sh` (SUFFIX=_v1 -> output/NAJAA_LG_Subscribe_Washer_Dryer_v1.mp4).

## Versi CERIA & BERTENAGA (projek/washer/ceria)
- Diminta 2026-12-02. Palet teal/kuning/pink/ungu, font Fredoka, sari kata pop setiap perkataan dengan sorotan warna, lencana nombor berputar + emoji, transition jalur warna, denyutan zoom ikut beat (121 BPM, setiap 2 ketukan).
- Ilustrasi susunan front load asing (sticker washer & dryer dipotong daripada IMG_9609, dilabel "ilustrasi susunan"): STACKING pada "secara", SEBELAH MENYEBELAH pada "sebelah".
- Muzik: "Feel Good (Instrumental Version)" — PØW, Epidemic Sound, recording 9d32c212-a67f-43ac-b7ff-4f1d01e40ece, edit 48.5 s (`assets/muzik/ES_FeelGood_POW_48s.wav`).
- Storyboard ceria diluluskan; render: projek/washer/ceria/finalize.sh -> output/NAJAA_LG_Subscribe_Washer_Dryer_CERIA.mp4. Nota: skrip (gsap) mesti fail sebenar, bukan symlink, atau render HyperFrames gagal.
- Ilustrasi susunan kini guna gambar rujukan pengguna (`assets/logo/ref/washer_dryer_stack_side.webp`, latar lutsinar; dipotong jadi ref_stack.png & ref_side.png). Tambahan: gelang cahaya merah berdenyut dari tanda "+", kilauan drum berputar.

## Versi MODERN MINIMAL (projek/washer/minimal) & DARK TECH (projek/washer/darktech)
- Diminta 2026-12-02 untuk perbandingan. Footage, suara, enjin masa dan ilustrasi (gambar rujukan pengguna) sama dengan versi ceria.
- Minimal: Inter Display, putih/kelabu + merah LG #A50034, nombor nipis 01–04, garis bawah merah pada perkataan, wipe bersih dengan garis merah. Muzik "Glorious (Instrumental Version)" — Adelyn Paik / Anders Lystell, Epidemic 941039ee-edf6-4fde-9e9c-87be01025399, edit 49 s.
- Dark tech: footage digelapkan + rona biru, garis imbasan, HUD penjuru, JetBrains Mono, neon cyan, transition imbasan + glitch. Muzik "Runaway" — Otherguys, Epidemic 16342ff2-d5b3-48db-b6ae-eb39c20a8044, edit 49 s.
- Storyboard kedua-dua versi dihantar — menunggu kelulusan untuk render (bersama versi ceria dengan ilustrasi baharu).

## Versi CALLOUT (projek/washer/callout) — gaya rujukan TikTok pengguna (IMG_9648, rujukan gaya sahaja)
- Plan diluluskan 2026-12-02. Enjin masa = versi ceria. Caption ditaip + keyword kuning, callout + anak panah ke mesin,
  kad 4 pilihan bernombor, kad Washer + Dryer, ilustrasi stacking/sebelah menyebelah, ❌ 2 Mesin / ✅ 1 Mesin: Basuh + Kering,
  👉 panel kawalan WashTower, kad undian, mockup telefon "PM Najaa", end card kuning.
- Muzik: "Lately (Instrumental Version)", Epidemic d0686454-e23f-4522-b79e-77a70b894c06, edit 49 s (`assets/muzik/ES_Lately_49s.wav`).
- Storyboard v1 dihantar.

## Versi MINIMAL x CALLOUT (projek/washer/callout_min) — diminta 2026-12-02 ("sama mcm peti ais")
- Renderer sama dengan projek/fridge/callout_min; FX sama dengan versi callout washer (telefon di kiri). Muzik ES_Lately_49s.
- Storyboard v1 dihantar.
- MINIMAL x CALLOUT diluluskan & dirender -> output/NAJAA_LG_Subscribe_Washer_Dryer_MINIMAL_CALLOUT.mp4.
- v3 (2026-12-02): pengguna dapat notis content disclosure TikTok; butang biru palsu + tangan tekan dibuang (tiru UI TikTok), diganti teks 'Tekan button BIRU 👇' dan 'Atau terus PM NAJAA 💬'. Storyboard dihantar — menunggu kelulusan.
