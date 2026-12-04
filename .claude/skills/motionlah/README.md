# MotionLah — skill motion graphic untuk Claude Code

Buat video motion graphic cukup dengan bersembang. Ceritakan idea anda kepada Claude Code,
skill ini yang uruskan konsep, animasi, voiceover, kesan bunyi, sampai fail MP4 siap muat naik.

**Versi 1.0.0** · dibina atas [Bang Motion](https://github.com/bangtutorial/bang-motion)
v1.19.0 karya Bang Tutorial (lesen MIT). Lihat `CREDITS.md`.

## Apa yang anda boleh buat

| Jenis | Tempoh biasa |
|---|---|
| Video promo & iklan produk | 15–40 saat |
| Intro channel, opener, bumper | 3–12 saat |
| Kinetic typography | 10–60 saat |
| Demo aplikasi / SaaS | 20–60 saat |
| Explainer (kartun, jurnalisme visual, katalog, lakaran vintaj, aksi berterusan) | 30–90 saat |

Format 16:9 (YouTube), 9:16 (Reels, TikTok, Shorts), atau 1:1 (feed).

## Apa yang perlu disediakan

1. **Claude Pro** (atau pelan di atasnya), sebab Claude Code sudah termasuk.
2. **Claude Code**, boleh guna aplikasi desktop Claude atau terminal.
3. **ElevenLabs** untuk voiceover, kesan bunyi dan muzik latar (pilihan, tapi disyorkan).
   Dua cara:
   - **Connector** (paling mudah, untuk suara + kesan bunyi): **Customize → Connectors → cari
     ElevenLabs → Connect → log masuk ElevenLabs**. Tak perlu API key.
   - **API key** (perlu untuk muzik latar): buat kunci di laman ElevenLabs (**Developers → API
     Keys**), kemudian minta Claude "sediakan API key ElevenLabs". Claude beri satu arahan untuk
     Terminal; tampal kunci di situ (tidak kelihatan), dan ia disimpan dalam fail `.env`.
     **Jangan tampal kunci dalam sembang.**
4. Untuk eksport MP4: **Google Chrome**, **Python 3**, dan **ffmpeg**. Tak perlu hafal
   caranya. Kalau belum ada, Claude akan tawarkan untuk pasangkannya.

## Cara pasang

**Cara paling senang:** buka Claude Code, lampirkan fail zip ini, kemudian taip:

```
pasang skill daripada zip ini ke folder skill Claude Code
```

**Cara manual:** ekstrak zip, kemudian alihkan folder `motionlah` ke:

| Sistem | Lokasi |
|---|---|
| Mac / Linux | `~/.claude/skills/motionlah` |
| Windows | `C:\Users\<nama-anda>\.claude\skills\motionlah` |

Tutup kemudian buka semula Claude Code. Semak dengan menaip: `skill motionlah dah aktif?`

> Dah pasang skill motion graphic lain (contohnya Bang Motion)? Guna satu sahaja supaya Claude tak keliru.

## Cara guna

Mulakan sembang baharu untuk setiap video, kemudian nyatakan 5 perkara ini:

1. **Nak buat apa**: promo, intro, explainer, …
2. **Topik atau produk** + bahan kalau ada (logo, gambar, pautan)
3. **Untuk siapa**
4. **Tempoh**
5. **Format**: 16:9, 9:16, atau 1:1

Contoh:

```
buat video promo 20 saat untuk kedai mamak "Selera Kita", sasaran pelajar universiti,
format 9:16 untuk Reels. guna voiceover dan kesan bunyi daripada ElevenLabs. logo dilampirkan.
```

```
buat explainer 60 saat: kenapa langit berwarna biru? gaya kartun, untuk murid sekolah rendah,
16:9, guna voiceover suara perempuan yang mesra.
```

Aliran kerja:
1. Claude tawarkan **3 konsep**, kemudian anda pilih satu.
2. Claude tulis **skrip setiap babak**, kemudian anda luluskan.
3. **Voiceover & kesan bunyi** dihasilkan di ElevenLabs. Babak pertama diuji dulu supaya jimat kuota.
4. Animasi dibina mengikut suara. Anda boleh terus buka `index.html` dalam pelayar.
5. **Revisi cukup 1 ayat**, contohnya "logo besarkan sikit" atau "babak 3 terlalu lama".
6. **Eksport MP4**: taip `render jadi mp4`. Saiz fail dihadkan (CRF 20, maksimum ±12 Mbps), iaitu paling
   besar lebih kurang 90 MB seminit.

## Kandungan pakej

```
SKILL.md                     peraturan & aliran kerja (dibaca Claude)
references/
  suara-elevenlabs.md        voiceover + kesan bunyi ElevenLabs, AUDIO_PLAN, render bersuara
  opener-konsep.md           19 konsep opener/promo
  explainer.md               6 gaya explainer
  techniques.md              tipografi, kamera, transisi, latar
  anti-ppt.md                supaya hasilnya video, bukan slide
  kartun-panggung.md         explainer kartun pentas berwatak
  architecture.md, roadmap.md, ae-bridge-higgsfield.md
assets/                      7 starter (dah siap suara)
scripts/
  render_mp4.py              render MP4 bersuara (Python + Chrome + ffmpeg)
  vo-pauses.html             pengesanan jeda voiceover dalam pelayar
  snap.mjs, export-frames.mjs, serve.py, kepala-ekspresi.py, ae/
```

## Lesen

MIT. Lihat `LICENSE` dan `CREDITS.md`. Video yang anda buat ialah hasil karya anda. Sila semak juga
syarat penggunaan setiap perkhidmatan, contohnya ElevenLabs untuk penggunaan suara komersial.
