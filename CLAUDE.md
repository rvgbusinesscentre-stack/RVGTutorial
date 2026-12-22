# Projek Video Editing NAJAA

- Repo ini terutamanya untuk kerja video editing projek NAJAA.
- Pengecualian (diluluskan pengguna 2026-12-22): projek video umum (bukan NAJAA) dibenarkan dalam ruang berasingan — footage di `raw/general/<projek>/`, kerja di `projek/general/<projek>/`, hasil di `output/general/`. Jangan campur dengan fail NAJAA. Rujukan gaya (DNA) disimpan di `dna/`.
- Berkomunikasi dengan pengguna dalam Bahasa Melayu (santai).
- Video asal masuk ke `raw/`, hasil siap ke `output/`, aset (muzik, logo, font) ke `assets/`.
- Jangan ubah atau padam fail dalam `raw/`; sentiasa tulis hasil ke `output/`.
- Fail video tidak di-commit ke git (lihat `.gitignore`). Container cloud bersifat sementara, jadi hantar hasil siap kepada pengguna terus.
- Alat utama: ffmpeg/ffprobe. Untuk caption automatik atau rough cut, boleh guna connector AI Producer (OpusClip) atau Descript jika pengguna setuju.
- Catat setiap kerja edit dalam `LOG.md` (tarikh, fail asal, apa yang dibuat, fail hasil).

## Master Knowledge (wajib rujuk)

- Rujukan utama: `FA_VGC_MASTER_KNOWLEDGE.md` dalam Google Drive pengguna (file ID `1ELPdareahBd--oMgUA705L3E8zDKtUUB`). Pada awal sesi, ambil melalui connector Google Drive dan simpan di `knowledge/` (folder ini di-ignore; repo public, jangan commit isinya).
- Aliran wajib: semak bahan → plan → pengguna approve plan → bina komposisi + gambar storyboard (PNG/JPG bernombor) → **berhenti, tunggu "ok storyboard"** → render preview → semak & baiki → export akhir.
- Jangan render sebarang video (termasuk preview MP4) sebelum storyboard diluluskan.
- Framework komposisi/animasi: HyperFrames; ffmpeg sebagai alat bantu media. Jika HyperFrames tiada, laporkan dahulu sebelum tukar framework.
- Formula skrip: HKA (~8 s), HIKA (~20 s), SEEIUWTOA (~40 s). Gaya bahasa santai.
- Footage yang diberi: guna sepenuhnya, jangan trim/potong ayat kecuali diminta. Jangan teka perkataan kabur dalam sari kata; tanya.
- Export: 1080×1920 (atau 1920×1080), 30 fps CFR, H.264 High yuv420p CRF 14–16 preset slow, BT.709 julat TV (ditag), GOP 60, AAC 48 kHz stereo 256 kb/s, −14 LUFS / ≤ −1.5 dBTP, `+faststart`.
- Simpan versi lama (v1, v2…) dalam arkib; jangan tulis ganti.
