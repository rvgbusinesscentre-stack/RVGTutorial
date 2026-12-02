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
