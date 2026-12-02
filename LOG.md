# Log Edit Video NAJAA

| Tarikh | Fail asal | Kerja edit | Fail hasil |
|---|---|---|---|
| 2026-11-29 | ALL FRIDGE PRODUCT PROJCT (19 klip) | Semak bahan, transkrip, draf plan v1 (`projek/fridge/PLAN.md`) — menunggu kelulusan | — |
| 2026-11-29 | ALL FRIDGE PRODUCT PROJCT | Plan v1 diluluskan. Komposisi HyperFrames (`projek/fridge/comp/`) dan storyboard v1 (18 frame, 3 helaian, ~43.7 s) dihasilkan. Menunggu "ok storyboard" | — |
| 2026-11-29 | ALL FRIDGE PRODUCT PROJCT | v2: gaya premium (emas/hitam), logo LG Subscribe atas tengah, 14 transition, Ken Burns, SFX whoosh. Preview `output/FRIDGE_preview_v2.mp4` (44 s, −15.4 LUFS). Pembaikan sari kata perkataan berganda menunggu render seterusnya | FRIDGE_preview_v2.mp4 |
| 2026-11-29 | ALL FRIDGE PRODUCT PROJCT | v3: tambah segmen SIDE BY SIDE (9530, 9553), reaksi 9549 pada "ribuan ringgit", jeda senyap dibuang ikut audio sebenar (atas permintaan pengguna), B-roll 1.4x, montaj CTA, 29 potongan, tajuk kinetik + impact. ~41.3 s | FRIDGE_preview_v3.mp4 |
| 2026-11-29 | 10 klip upload pengguna (raw/upload_1: intro, video_1, v2–v4, v6–v10) + IMG_9536 ganti v5 | v4: ikut susunan klip pengguna, kekalkan potongan dalaman, gaya v3 di atas; CTA kini penyampai depan kamera (v9, v10). ~41.5 s | FRIDGE_preview_v4.mp4 |
| 2026-11-29 | + v4_s, v5 (upload) | Susunan akhir pengguna: intro, video_1, v2, v4_s (ganti v3), v4, v5, v6–v10, end card. Teks v4_s "Side by side" (ASR dengar "Saya baik-baik") perlu disahkan. 41.3 s | FRIDGE_preview_v5.mp4 |
| 2026-11-29 | v5 | Pengguna rasa v5 tiba-tiba laju: audio v5 disahkan sama kelajuan (korelasi 1.0 dengan IMG_9536); punca ialah jeda dalaman 0.21 s yang dibuang. Jeda dikekalkan untuk v5 (keep_pauses), ekor 0.3 s | FRIDGE_preview_v6.mp4 |
| 2026-11-29 | v4_ss (4K) | Ganti v4_s dengan v4_s versi 4K (v4_ss). Preview v6 (pembaikan v5 sahaja) digantikan v7 | FRIDGE_preview_v7.mp4 |
| 2026-11-29 | v5_s, v5ss (4K) | Ganti v6 (saat 16) dengan v5_s + v5ss, disambung pada senyap 4.88 s dalam VO asal IMG_9537. 43.0 s | FRIDGE_preview_v8.mp4 |
| 2026-11-29 | v7 | Buang cutaway IMG_9549 (pegang kepala) pada "ribuan ringgit" saat 24, pengguna rasa tiba-tiba. 43.0 s | FRIDGE_preview_v9.mp4 |
| 2026-11-29 | Semua klip | Sari kata: "Ejap"→"Eh jap", "survei"→"survey". EXPORT AKHIR: 1080x1920, 30 fps, H.264 High yuv420p CRF 16, BT.709 TV, keyframe 2 s, AAC 256k 48 kHz stereo, −14.7 LUFS / −1.8 dBTP, faststart, 43.0 s, 51.8 MB | NAJAA_LG_Subscribe_All_Fridge_FINAL.mp4 |
| 2026-11-29 | v10 | Tutup kamera ke siling di hujung v10: B-roll side by side (9553) dari "lama", pan peti ais (9547) dari "nak". Export akhir semula: −14.4 LUFS / −2.0 dBTP, 43.0 s, 52.0 MB | NAJAA_LG_Subscribe_All_Fridge_FINAL.mp4 |
| 2026-11-29 | Semua | Kurangkan shot dalam side by side (v5ss: dispenser 9554 + pan 9547; v10: pan 9526), end card guna pan peti ais hitam 9547. Muzik: Epidemic Sound "VOGUE" (BLUE STEEL), edit 43.3 s, dengan ducking sidechain. Suara: highpass + compressor + gain. Akhir: −13.9 LUFS / −3.6 dBTP, 42.9 s | NAJAA_LG_Subscribe_All_Fridge_FINAL.mp4 |
| 2026-11-29 | intro, v5ss, v7, v10, end card | Buang shutter: intro di-crop 80% (u_intro_crop), v7 visual diganti B-roll (9556, 9547, 9557) dengan suara asal, v5ss "pun" -> 9550, v10 "lama" -> 9555 dan "nak" -> 9526, end card -> 9547 @4.6. Skrip export akhir: projek/fridge/comp/finalize.sh. −13.9 LUFS / −3.6 dBTP, 42.9 s | NAJAA_LG_Subscribe_All_Fridge_FINAL.mp4 |
| 2026-11-29 | Semua | Versi SMOOTH atas permintaan pengguna: semua transition jadi crossfade 0.35 s, jump cut fade 0.12 s, buang impact/gegaran/kilatan/whoosh, tajuk naik perlahan, sari kata fade kumpulan + sorot emas, label fade, kilauan logo 2 kali. Versi gempak diarkib di comp/archive/v5_gempak. 42.7 s, −13.8 LUFS | NAJAA_LG_Subscribe_All_Fridge_FINAL.mp4 |
| 2026-12-02 | washer dryer (7 klip Drive) | Projek baru: semak bahan, transkrip, draf plan v1 gaya Fresh & bersih (projek/washer/PLAN.md) — menunggu kelulusan | — |
