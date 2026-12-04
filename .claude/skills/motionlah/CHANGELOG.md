# Sejarah perubahan — MotionLah

## 1.1.0 · 4 November 2026

**Baharu**
- Laluan B **API key ElevenLabs**, selain connector (laluan A). Perlu untuk muzik latar, kerana
  connector pasaran menolak permintaan muzik; juga sandaran bila connector terputus.
- `scripts/suara_api.py` (Python 3, tanpa pip): `kunci` menyimpan kunci ke `.env` dengan input
  tersembunyi (fail 600), `semak` (baki kredit), `senarai-suara`, `vo` (`eleven_v4`, `ms`; terus
  daripada jadual `vo-script.md`, `--babak 1` dahulu, `--kering` untuk anggaran percuma), `sfx`
  (`eleven_text_to_sound_v2`), `muzik` (`music_v1` instrumental atau `music_v2` per bahagian),
  `transkrip` (semak sebutan). Kunci tidak pernah dicetak; `.env` dicari dari folder projek ke
  atas, jadi satu kunci di folder kerja cukup untuk semua projek.
- `references/suara-elevenlabs.md`: §1 pilih laluan (jadual A/B), §1B cara buat kunci
  (Developers → API Keys, Restrict Key, had kredit) dan peraturan keselamatan kunci, §5B muzik
  latar, §6B simpan fail melalui API.

**Diubah**
- `SKILL.md`, `README.md`: suara melalui connector atau API key; muzik hanya melalui API key;
  jangan sekali-kali minta kunci dalam sembang.

**Dibaiki**
- `scripts/render_mp4.py`: campuran audio kini bermula dengan input senyap (`anullsrc`)
  sepanjang DUR. Dengan ffmpeg 9.0.2, bila tiada bunyi berjalan hingga hujung, `apad` kadang
  terlangkau (WAV 40,72 saat dan bukan 42,3 saat) lalu `-shortest` memotong video.
- `scripts/render_mp4.py`: semakan selepas render (bingkai = DUR × fps, audio = DUR); jika
  gagal, fail jadi `-gagal.mp4` dan skrip keluar bukan sifar.
- `scripts/render_mp4.py`: Chrome memilih port DevTools sendiri (`--remote-debugging-port=0`
  + `DevToolsActivePort`), jadi render serentak tidak lagi berlanggar pada port tetap.

## 1.0.0 · 31 Oktober 2026

Keluaran pertama MotionLah, berasaskan Motion Format 1.0.0.

**Diubah**
- Nama skill `motion-format` → `motionlah`.
- Semua `.md`, mesej `render_mp4.py`, dan teks starter ke Bahasa Melayu.
- `references/suara-elevenlabs.md`: suara Melayu, `eleven_v4`, angka Melayu, rujukan kelajuan dan kredit baharu.
- Contoh brief bertema Malaysia.

**Dibuang**
- Rujukan Pakej Gaya Explainer Kartun (produk Motion Format).

---

(Sejarah Motion Format di bawah dikekalkan.)

# Riwayat perubahan — Motion Format

## 1.0.0 · 28 September 2026

Rilis pertama, berbasis Bang Motion v1.19.0 (riwayat versi sebelumnya ada di
<https://github.com/bangtutorial/bang-motion>).

**Baru**
- `SKILL.md` → nama `motion-format`; bagian "cara kerja untuk pemula": rumus brief 5 hal,
  alur 7 langkah, revisi 1 kalimat, folder proyek baku.
- `references/suara-elevenlabs.md` → plugin ElevenLabs (tanpa API key), naskah VO per adegan,
  pilih suara, hemat kuota (tes adegan 1 dulu), efek suara, menyimpan berkas, menyusun
  timeline dari durasi VO, `AUDIO_PLAN`, checklist suara.
- `scripts/render_mp4.py` → render frame-by-frame lewat Chrome headless (tanpa Node),
  mix VO + SFX + musik opsional, loudness ±-15 LUFS; opsi `--sampai`, `--fps`, `--out`,
  `--tanpa-audio`; mendeteksi Chrome/Edge/Chromium dan ffmpeg di Mac, Windows, Linux;
  mengikuti ukuran panggung (`OPENER.W/H`) untuk 9:16 dan 1:1.
- Blok "SUARA Motion Format" di ketujuh starter: `window.AUDIO_PLAN` (vo/sfx/music) yang
  mengikuti timeline (scrub, pause, loop) dan menahan video di frame awal bila autoplay
  bersuara diblokir.
- Jalur connector ElevenLabs yang teruji: generate → baca status → unduh `media[].url`
  (kedaluwarsa ±2 jam) dengan curl; selalu 1 variasi per generate; rujukan kredit.
- Dukungan Paket Gaya: SKILL.md dan `explainer.md` mendeteksi `references/gaya-kartun-mf.md`
  (Paket Gaya Explainer Kartun) dan menjadikannya rekomendasi pertama untuk explainer edukasi.

**Diubah**
- Alur kerja langkah 6–7 dan checklist: suara dibuat sebelum animasi, render bersuara lewat
  `render_mp4.py`, render cek 8 detik sebelum render penuh.
- `references/explainer.md`: pilihan suara di "Langkah nol" dan "Penyerahan" mengutamakan
  ElevenLabs; retime tetap tersedia untuk VO rekaman sendiri.
- Judul starter "Motion Format — …"; komentar atribusi Bang Motion dipertahankan.

**Dihapus dari paket**
- Manifest plugin Bang Motion (`.claude-plugin/`), galeri `docs/`, dan ikon Bang Motion.
