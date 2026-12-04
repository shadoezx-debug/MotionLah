---
name: motionlah
description: Buat motion graphic dan video melalui sembang — video promo, iklan, opener, intro channel, bumper, kinetic typography, demo produk/SaaS, dan explainer (kartun, jurnalisme visual, katalog, lakaran, aksi berterusan) 16:9, 9:16 atau 1:1 — guna HTML + CSS + GSAP, lengkap dengan voiceover, kesan bunyi dan muzik latar daripada ElevenLabs (connector atau API key), kemudian dirender jadi MP4 bersuara. Guna skill ini setiap kali pengguna minta "buat video", "video promo", "iklan", "opener", "intro", "motion graphic", "animasi", "bumper", "kinetic typography", "explainer", "video penerangan", "kandungan Reels/TikTok/Shorts animasi", nak tambah voiceover, kesan bunyi atau muzik latar, nak render animasi web jadi MP4, atau merungut hasil animasi "nampak macam slide/PPT" — walaupun mereka tak sebut perkataan "motion graphic". Juga untuk explainer kartun yang dibina terus dalam After Effects melalui bridge/MCP Higgsfield.
license: MIT
metadata:
  author: MotionLah
  version: "1.1.0"
  updated: "2026-11-04"
  based_on: "Motion Format 1.0.0, berasaskan Bang Motion v1.19.0 oleh Bang Tutorial (https://github.com/bangtutorial/bang-motion), lesen MIT"
---

# MotionLah — motion graphic melalui sembang, lengkap dengan suara

**v1.1.0 · MotionLah · MIT.** Dibina atas
**Bang Motion v1.19.0** karya [Bang Tutorial](https://youtube.com/bangtutorial) (MIT) —
seluruh hukum anti-PPT, starter, dan resipi teknikal berasal dari sana. Tambahan MotionLah:
aliran kerja untuk pemula melalui sembang, suara ElevenLabs (VO per babak + kesan bunyi melalui
connector atau API key, muzik latar melalui API key),
modul suara dalam semua starter, dan render MP4 bersuara tanpa Node. Butiran di `CREDITS.md`
dan `CHANGELOG.md`.

Kandungannya ialah hukum dan resipi untuk motion graphic yang bergerak seperti video, bukan
persembahan — patuhi sebelum menulis kod.

## MotionLah: cara kerja untuk pemula (baca dahulu)

Pengguna skill ini biasanya **bukan pengaturcara dan bukan animator**. Mereka mengarah melalui
sembang dengan bahasa harian. Maka:

- Balas dalam **Bahasa Melayu santai**, ayat pendek. Jangan paparkan kod dalam sembang
  kecuali diminta; ceritakan apa yang dibuat ("saya buat babak 2: logo muncul dari
  wap kopi").
- Istilah teknikal (easing, nisbah, overshoot) diterangkan dalam satu frasa pada kali pertama muncul.
- Setiap keputusan yang perlu dibuat pengguna diberi sebagai pilihan ringkas + satu cadangan.

### Rumus brief: 5 perkara

Brief yang lengkap mengandungi lima perkara. Ambil daripada mesej pengguna; tanya yang kurang
dalam SATU soalan (dengan default), jangan bertalu-talu.

| # | Perkara | Contoh | Default jika "terpulang" |
|---|---|---|---|
| 1 | Nak buat apa (jenis) | promo, intro saluran, explainer, kinetic type | — (wajib) |
| 2 | Topik/produk + bahan | kedai mamak "Selera Kita", logo, foto, pautan laman web | tanpa bahan → aset dilukis/di-generate |
| 3 | Untuk siapa | pelajar universiti, ibu muda, usahawan PKS | umum |
| 4 | Tempoh | 15 / 30 / 60 saat | promo 20 saat, explainer 60 saat |
| 5 | Format | 16:9 YouTube · 9:16 Reels/TikTok · 1:1 feed | 16:9 |

Tambah **suara**: voiceover + kesan bunyi ElevenLabs (default jika connector ElevenLabs
disambungkan atau API key sudah disimpan), kesan bunyi sahaja, atau tanpa suara. Muzik latar
hanya bila diminta, dan hanya melalui API key. Explainer tetap menggunakan "Langkah sifar"
dalam `references/explainer.md` (gaya dipilih dalam soalan yang sama).

### Aliran MotionLah

1. **Brief** (5 perkara + suara) — satu soalan jika ada yang kurang.
2. **Style brief + 3 konsep** (Hukum #3) — pengguna memilih satu. Tanpa persetujuan, jangan
   tulis kod.
3. **Skrip per babak** → `vo-script.md` (juga untuk video tanpa VO: ayat skrin per
   babak).
4. **Suara ElevenLabs** — VO per babak + kesan bunyi (+ muzik jika diminta), SEBELUM
   animasi, supaya masa (timing) mengikut suara. Laluan A connector atau laluan B API key
   (`scripts/suara_api.py`). Baca `references/suara-elevenlabs.md` §1.
5. **Bina animasi** daripada starter yang betul; isi `window.AUDIO_PLAN`.
6. **Pratonton & revisi 1 ayat** — lihat di bawah.
7. **Render MP4 bersuara** — `scripts/render_mp4.py`, semak 8 saat dahulu kemudian render penuh.

### Revisi 1 ayat

Pengguna akan meminta revisi dengan ayat pendek: "logo lebih besar", "babak 3 terlalu lama",
"suara kurang semangat". Uruskan begini:

1. Tentukan SASARAN (babak/elemen/suara mana) dan PERUBAHAN. Jika sasaran kabur, agak
   yang paling mungkin dan nyatakan agakan anda dalam satu ayat, jangan tanya balik
   kecuali memang betul-betul tidak dapat diagak.
2. Ubah HANYA sasaran itu. Babak, warna, dan masa (timing) lain tidak disentuh kecuali pengguna
   memintanya.
3. Revisi suara: generate semula perenggan itu sahaja, ukur tempohnya, alih `at` babak
   selepasnya jika tempoh berubah.
4. Tangkap semula saat yang berubah (snap/`?debug=1`), kemudian laporkan satu ayat:
   "Babak 3 sekarang 2 saat lebih pantas, logo 30% lebih besar."

### Folder projek piawai

```
nama-projek/
  index.html          # satu fail, klik dua kali untuk menonton
  vo-script.md        # skrip + suara yang digunakan
  assets/audio/       # vo1.mp3 … voN.mp3, sfx-*.mp3, (music.mp3 jika diminta)
  assets/img/         # logo, foto, cutout
  nama-projek.mp4     # hasil render
```

Buat folder projek baharu untuk setiap video (bukan di dalam folder skill). Laluan API key:
`.env` (kunci ElevenLabs) tinggal di folder kerja induk, bukan dalam folder projek; jangan
sekali-kali dibaca, dicetak, atau dikongsi. Satu video =
satu sembang baharu jika boleh, supaya keputusan video lama tidak terbawa.

## Prasyarat — hanya pelayar

Deliverable (`index.html`) hanya perlu pelayar moden + internet untuk CDN
(GSAP, fon). Python dan Node **pilihan**, digunakan hanya untuk alat kerja:
`scripts/serve.py` (pelayan no-cache, hanya perlu jika menggunakan module lokal),
puppeteer (snapshot/pengesahan automatik, `scripts/export-frames.mjs` → MP4).
**Laluan MP4 MotionLah (disyorkan):** `scripts/render_mp4.py` — cukup Python 3 +
Google Chrome + ffmpeg, tanpa Node/puppeteer, dan terus mencampur suara daripada
`AUDIO_PLAN`. `export-frames.mjs` kekal tersedia sebagai alternatif (tanpa audio).
Jika pengguna tiada kedua-duanya: (1) tetap bina satu-fail, buka dengan
klik dua kali; (2) sahkan visual melalui `?debug=1` (panel scrub) dan
tangkapan skrin manual pada saat kunci; (3) MP4 melalui rakaman skrin (OBS / rakam
tab pelayar) — terangkan bahawa hasil rakaman skrin boleh drop frame, dan render
frame-demi-frame perlukan Node. Jangan sekali-kali buat deliverable yang perlukan
`npm install` untuk DITONTON.

**ffmpeg juga pilihan.** Semak dahulu (`ffmpeg -version`); jika tiada:

| Keperluan | Dengan ffmpeg | Tanpa ffmpeg |
|---|---|---|
| Sinkron VO (sempadan ayat/perenggan) | `silencedetect` | `scripts/vo-pauses.html` — buka dalam pelayar, pilih audio, salin `SEG`/`PARA`; hasilnya sama persis (Web Audio, tanpa pemasangan) |
| Tempoh/format audio | `ffprobe` | angka `DUR` daripada vo-pauses.html; pelayar memainkan wav/mp3/m4a/ogg terus |
| Export MP4 | `scripts/render_mp4.py` (frame + suara) | tiada MP4 — tawarkan pemasangan satu arahan (`winget install Gyan.FFmpeg` / `brew install ffmpeg`) atau rakam skrin |
| Mempelajari video rujukan (ekstrak frame) | `fps=` + `tile=` | minta pengguna hantar tangkapan skrin pada saat kunci, atau buka videonya dalam pelayar dan tangkap pada saat tertentu |

Tanpa ffmpeg aliran explainer tetap lengkap sehingga sinkron VO; hanya MP4 yang
memerlukan pemasangan.

## Player — tiada, autoplay, loop

Default deliverable: **tanpa panel/player apa pun di skrin**, terus
dimainkan apabila dibuka, dan berulang dari awal apabila tamat (`onComplete →
play(0)`; jika ada suara, audio turut diulang). Kawalan tersembunyi: R ulang,
Space jeda. Panel scrub/jam hanya muncul dengan `?debug=1` (alat semakan),
dan `?clean=1` menahan autoplay untuk export. Ada suara? Cuba `play()`
terus; jika disekat pelayar, tahan pada frame 0 dan mula pada klik
pertama — tanpa teks "ketik untuk mula". Ini sudah tertanam dalam kedua-dua
starter.

## Larangan struktur — ujian PPT yang boleh disemak secara mekanikal

Model lain (dan anda, jika penat) akan jatuh ke corak ini walaupun sudah membaca
hukum di bawah. Sebelum menyerahkan, semak KOD, bukan perasaan:

1. `grep -c "class=\"scene\"\|<section" index.html` — jika ≥ 3 babak
   berupa `<section>` yang dihidupkan-dimatikan dengan `autoAlpha`/opacity
   → itu slide deck. Babak mesti bertukar kerana DUNIA/KAMERA bergerak
   (kamera bergerak, whip ke sudut lain, push-through, latar bertukar),
   bukan kerana section di-fade. Pengecualian yang sah: **kartun pentas**
   (`references/kartun-panggung.md`) menggunakan cut/alih 96 px antara pentas
   — dibenarkan, kerana setiap pentas hidup sepenuhnya (≥10 benda beraksi), bukan
   gambar pegun yang di-fade.
2. Ada benang merah visual yang bertahan: satu subjek (aksi berterusan) ATAU
   satu dunia kolaj/kertas/putih yang disusuri kamera (kartun, foto,
   katalog, lakaran). Foto full-bleed bertukar-tukar tanpa dunia bersama →
   PPT. Satu gambar + satu ayat per babak, bertukar setiap babak →
   tetap tayangan slaid walaupun kameranya bergerak: setiap babak 3–5 elemen yang
   masuk berperingkat per frasa (explainer.md "Satu babak = 3–5 elemen").
3. Setiap babak kira nod teks: eyebrow/kicker + tajuk + body/kredit = 3
   peringkat → PPT. Maksimum dua: satu angka/ayat besar + satu label dunia.
   Dokumen/cop/blok tarikh berisi ≤ 3 baris pendek dikira objek,
   bukan peringkat teks.
4. Ken Burns (scale 1.0→1.05 pada foto) sebagai satu-satunya gerakan → PPT.
   Gerakan setiap saat mesti datang daripada BAHASA GERAKAN LATAR yang dipilih dalam
   style brief daripada menu `techniques.md` §7c (kamera bernafas pada latar
   bertekstur, gradien berpindah, blob terapung, grain hidup, sapuan
   cahaya per segmen, bentuk besar berputar perlahan, zarah naik, grid
   bernafas, teks hantu beralih, Ken Burns + parallax…). Palang/garis/
   potongan yang melintas ke sisi ("lane", "range", "streak", hujan
   zarah mendatar) SUDAH digunakan dua projek berturut-turut dengan nama
   berbeza — itu bukan default; hanya jika tema memang kelajuan/aliran,
   dan tidak boleh dua projek berturut-turut.
5. Transisi hanya fade + scale bump + light leak pada semua cut → templat PPT.
   Whip ke sudut lain, cut ke instrumen (peta/speedometer/profil), push-through.
6. Explainer dimulakan daripada starter GAYANYA: `starter-explainer-kartun`,
   `-jurnalisme`, `-katalog`, `-sketsa` (mod kolaj: kamera menyusuri aset
   pegun), `starter-explainer` (aksi berterusan: dunia mengalir), atau
   `starter-explainer-panggung` (kartun pentas: satu pentas per babak,
   rig sendi, kamera hanya di dalam pentas). Yang kolaj satu rig; yang
   pentas rignya lain. BUKAN daripada `assets/starter-opener.html`
   (opener teks), dan bukan dari kosong.

7. **Miniatur ialah slide.** Kamera zum < 1,08 sehingga rumah sebesar ibu
   jari dan tanah kosong mengisi separuh skrin → PPT walaupun semuanya bergerak.
   Dunia dipecahkan menjadi pentas sebesar frame, bukan satu peta besar yang
   diteroka (`kartun-panggung.md` Hukum 1).

8. **Rangka templat (opener/promo).** Semak rundown dan kod: babak pertama
   berupa teks yang diperbesar kemudian keluar ke kiri; tiga tile/kad ciri
   sejajar; kotak input/searchbar yang ditaip; urutan hook → ciri → ciri →
   janji → logo → CTA. Dua atau lebih tanpa dakwaan konsep → templat, walaupun
   kulitnya baharu. Pilih semula rangka daripada `references/opener-konsep.md`.

Gagal satu perkara sahaja → rombak sebelum ditunjukkan kepada pengguna.

## Jenis kerja yang dicakup

Skill ini untuk motion graphic web secara UMUM. Explainer hanya salah satu
jenis — ia ada dokumen sendiri kerana strukturnya berbeza, bukan kerana ia
yang utama.

Starter dinamakan mengikut kategorinya: `starter-opener.html` untuk opener, promo,
bumper, intro, dan kinetic typography; `starter-explainer-*.html` untuk explainer,
dengan akhiran mod/gaya (`-kartun`, `-jurnalisme`, `-katalog`, `-sketsa` = kolaj;
tanpa akhiran = aksi berterusan; `-panggung` = kartun pentas). Kartun pentas ialah
mod explainer (gaya 6), bukan kategori sendiri: tujuannya tetap menerangkan dengan
VO, yang berbeza hanya cara penghasilannya.

| Jenis | Tempoh lazim | Ciri | Resipi |
|---|---|---|---|
| Opener / promo produk | 25–40 saat | satu konsep daripada menu (rangka lahir daripada produk, bukan urutan baku), satu detik istimewa, penutup jenama | `references/opener-konsep.md` + aliran kerja di bawah + `references/techniques.md` |
| Bumper / ident / logo sting | 3–8 saat | logo build-on, satu gerakan tandatangan, siap sebelum penonton sedar | `techniques.md` (logo build-on, light leak) |
| Intro / outro saluran | 5–12 saat | nama saluran + tandatangan gerakan yang sama setiap episod | aliran kerja di bawah |
| Kinetic typography / lirik | 15–60 saat | teks ialah subjek; split per perkataan/huruf; rentak mengikut audio | `techniques.md` (split + blur berarah, pan 3D per perkataan) |
| Title / lower third / bumper segmen | 2–6 saat | elemen kecil di atas footage, masuk-keluar bersih, latar lut sinar | `techniques.md` |
| Explainer / video penerangan | 30–90 saat | fakta bersumber, entiti dipaparkan, sudut pandang bertukar, lima gaya | `references/explainer.md` + starter per gaya |

## Explainer dan watak: baca sebelum menentukan shot

Untuk explainer kartun pendidikan flat berwatak (gaya keenam, **kartun
pentas**), atau revisi yang terasa seperti tayangan slaid/miniatur, baca
`references/kartun-panggung.md`: satu pentas per babak, zum 1,08–1,95,
berterusan di dalam pentas dan cut/alih 96 px di antaranya, rig sendi dengan
transform manual, sifar kapsyen, palet flat cerah. Bezakan ayat, beat visual,
framing, dan pertukaran pentas. Untuk membinanya terus dalam After Effects, baca
`references/ae-bridge-higgsfield.md`. Garis panduan khusus explainer ini memperjelas
peraturan opener di bawah; contoh fon, bilangan scene, dan kesan bukan resipi universal.

## Hukum #1 — Ini video, bukan slide

Penyakit paling biasa: model menyusun babak seperti slide — tajuk + sub-tajuk
+ body copy + deretan lencana. Itu terus dibaca "PPT" dan akan ditolak.

Peraturan kerasnya:

- **Untuk opener: satu ayat pendek + maksimum satu objek utama per babak.** Tiada
  kicker ("01 — CIRI"), sub-tajuk, perenggan keterangan, chip/lencana ciri,
  atau metadata teknikal (nama package, URL panjang). Chip, butang, dan label yang
  merupakan sebahagian UI produk yang sedang digunakan tidak termasuk.
- **Maklumat baharu = respons visual baharu.** Pada explainer, ubah keadaan/aksi
  dalam dunia yang sama jika masih berkaitan; pertukaran ayat tidak wajib menukar shot.
- **Senarai poin diganti visual, bukan automatik tiga tile.** Pilih cara daripada
  menu ciri dalam `references/opener-konsep.md` (satu ciri didemokan, perkataan
  bertukar, objek bertransformasi, kad dikocok, grid tile…); dua opener
  berturut-turut tidak menggunakan cara yang sama.
- **Babak mesti hidup.** Kamera boleh menetap apabila objek membawa aksi.
  Gerakkan kamera untuk mengikuti atau mendedahkan sesuatu; jangan bergantung pada
  teks fade/slide di atas latar pegun, atau pan/zum berulang pada semua segmen.
- **"Zum masuk-keluar" = saiz shot, bukan nafas kamera.** Jika video terasa statik atau
  pengguna minta zum, kamera menghampiri elemen yang sedang bercerita (medium close-up
  / close-up) kemudian mundur ke wide mengikut rentak isi; nafas beberapa peratus hampir
  tidak kelihatan (`techniques.md` §3b).

Baca `references/anti-ppt.md` SEBELUM mereka bentuk babak — mengandungi senarai
pelanggaran sebenar beserta pembetulannya.

## Hukum #2 — Deterministik atau mati

Tiada satu baris pun yang membaca jam sistem. Semua visual ialah fungsi
tulen bagi `tl.time()` (masa timeline GSAP): spektrum, angka berjalan,
zarah, gegaran kamera (sinus frekuensi tinggi, bukan `Math.random()`),
kedudukan objek yang "mengalir" (tween JARAK, bukan pengumpulan kelajuan per
frame). Akibatnya: scrub tepat seperti timeline After Effects, dan
render frame-demi-frame ke MP4 menghasilkan gambar yang serupa setiap kali.

## Hukum #3 — Gaya lahir daripada tema, bukan daripada starter, bukan daripada rujukan

Kegagalan yang biasa: opener untuk produk lain keluar dengan kulit TEPAT SAMA
dengan opener produk sebelumnya — gelap, aksen biru, glow, nebula, fon yang sama —
kerana model mengambil gayanya daripada starter. Animasinya mungkin bagus, tetap
gagal: opener ialah wajah produk, dan dua produk tidak boleh berwajah sama.

1. **Style brief dahulu, kod kemudian.** Sebelum menyentuh starter, tulis
   enam baris ini dan tunjukkan kepada pengguna bersama rundown babak:
   - tema/produk + tiga kata sifat perasaan yang ingin ditinggalkan;
   - **konsep & cap jari struktur** (opener/promo): tiga calon konsep daripada
     `references/opener-konsep.md`, satu dipilih dengan alasan daripada produk, kemudian
     `konsep · bilangan babak · objek utama setiap babak · pembuka · penutup`;
   - palet: satu warna utama DARIPADA jenama/tema (logo, ikon aplikasi, laman web,
     pembungkusan), satu warna latar, satu aksen — nyatakan hex DAN sumber setiap
     warna; warna yang bukan daripada jenama ditulis "terbitan: alasan";
   - fon display yang berkarakter sesuai dengan perasaan itu (bukan
     Poppins/Inter/Roboto/Montserrat/Arial) + fon pendamping; pengecualian:
     konsep dakwaan → cara → hasil menggunakan fon UI produk sendiri
     (`references/opener-konsep.md`);
   - penekanan teks: tanpa sorotan perkataan, atau satu bentuk sorotan (nyatakan) —
     sorotan perkataan PILIHAN, bukan bawaan setiap opener;
   - bahasa latar per segmen: satu arah daripada jadual "Arah gaya" untuk semua,
     atau rancangan pertukaran (segmen mana tukar, kepada apa, kenapa, dicetuskan oleh apa);
   - tandatangan gerakan: satu jenis gerakan yang diulang sebagai identiti
     (wipe objek, roll 3D per perkataan, kertas terbang, garis yang melukis,
     blok warna melanggar tepi…);
   - gerakan latar: satu bahasa daripada menu `techniques.md` §7c — bukan perkara
     yang sama dengan tandatangan gerakan, dan bukan automatik "benda melintas";
   - permukaan latar: daripada menu §7d (gradien/cahaya/tekstur/grainy gradient,
     ≥ 2 lapisan) — bukan flat;
   - gaya render objek: satu keluarga daripada menu `techniques.md` §7e (flat, clay,
     glossy, kaca, isometrik, realistik, garis neon…);
   - aset foto (jika konsep menggunakan foto orang/tempat/produk): sumbernya — foto
     pengguna, generate melalui MCP Higgsfield, atau stok berlesen — DITANYA
     kepada pengguna, serta senarai shot per babak (`references/opener-konsep.md` "Foto dalam
     opener");
   - transisi: tentukan sempadan mana yang memerlukan kesan dan mana yang cukup cut;
     pilih daripada menu §4c mengikut konteks, bukan wajib dua jenis atau wajib 3D;
   - satu detik istimewa (di mana kesan termahal digunakan, sekali sahaja).
2. **Starter ialah seni bina, bukan gaya.** Warna kelabu, fon sistem,
   dan latar WebGL dalam `assets/starter-opener.html` ialah PLACEHOLDER. Jika salah
   satunya masih kelihatan dalam hasil, gaya belum diterbitkan. Latar WebGL
   (nebula, habuk, grid, bloom) hanya satu bahasa latar daripada lapan;
   matikan jika arah gayanya lain.
3. **Rujukan = rentak, bukan kulit.** Daripada video rujukan ambil: tempoh setiap
   shot, jenis transisi, hierarki perhatian, tenaga, bahasa gerakan. JANGAN ambil:
   palet, fon, tekstur, susun atur, bentuk perhiasan, ayat, urutan babak,
   dan detik unik (pembuka/penutup khas, gimik sekali sahaja). "Buatkan
   seperti ini" bermaksud "setenaga ini", bukan "berwarna seperti ini";
   "guna style X" bermaksud kulit dan bahasa gerakan X, bukan babak X. Contoh
   urutan dalam `references/opener-konsep.md` diperlakukan sama: prinsip, bukan
   skrip (Hukum rangka #7).
   Meniru kulit rujukan = pelanggaran, walaupun pengguna yang menyuakannya —
   nyatakan itu dalam satu ayat kemudian tawarkan versi yang lahir daripada tema.
4. **Berbeza daripada projek sebelumnya — kulit DAN rangka.** Dua produk berbeza mesti berbeza pada
   sekurang-kurangnya tiga daripada empat: palet, fon, bahasa latar, tandatangan gerakan —
   termasuk bentuk sorotan perkataan jika digunakan (pill + bintang milik satu
   projek tidak boleh muncul lagi dalam projek lain). Rangkanya juga: konsep
   berbeza, atau ≥ 3 daripada 5 elemen cap jari struktur berbeza
   (`references/opener-konsep.md`). Warna baharu di atas urutan babak lama
   tetap templat.
   Jangan buka folder projek lama sebagai "contoh" — yang boleh diwarisi
   hanya peraturan dalam skill ini.
5. **Latar tidak default gelap.** Tanpa peraturan ini semua opener cenderung
   keluar gelap dengan nebula kerana starter dan contoh-contohnya gelap. Latar mengikut
   tema: gradien cerah, warna lembut, blok warna, kertas, foto, atau gelap
   — jadual "Arah gaya" ada sepuluh pilihan dan kebanyakannya tidak gelap.
   Contoh-contoh dalam skill ini (kertas cerah, nebula) hanya contoh, bukan
   templat yang dikunci.
   **Latar tidak pernah statik.** Sentiasa ada gerakan latar (§7c), dan warna
   latar BOLEH bertukar bila-bila masa diperlukan: mood/topik segmen berubah
   (masuk ke produk, masalah → penyelesaian, dakwaan → CTA), jenama
   berwarna-warni menuntut rentak warna, atau aksi di skrin memang mengubahnya (toggle
   dihidupkan, benda menutup kanta, ikon membesar memenuhi frame). Yang
   dijaga hanya dua: pertukaran ada pencetus yang kelihatan (wipe, benda, aksi
   UI, push ke bidang warna, cut pada rentak) — bukan cross-fade tanpa sebab
   yang terasa "tukar slide" — dan latar tidak dibiarkan satu warna pegun
   hanya kerana tidak pernah dipertimbangkan. Rancangannya ditulis dalam style brief.
6. **Bebas berekspresi.** Hukum-hukum di sini mengunci STRUKTUR (bukan
   slide), KONTRAS (teks boleh dibaca), dan KEBAHARUAN (tidak mengulang projek
   lain) — bukan ekspresi. Gradien kaya, cahaya, 3D, kedalaman, tekstur,
   warna berani digalakkan jika sesuai dengan tema. Yang dilarang hanya
   mengambil default termurah dan mengulanginya: balok rata menyapu, garis
   melintas, latar flat, kulit projek lain. Jika dua pilihan sama-sama
   memenuhi hukum, pilih yang lebih berani.
7. **Yang boleh sama dalam semua kerja:** hukum anti-PPT, rig kamera,
   determinisme, rentak masuk-keluar tak simetri, saiz teks minimum.

### Arah gaya (pilih satu; boleh gabung dua dengan sedar)

| Arah | Latar | Tipografi | Gerakan khas | Sesuai untuk |
|---|---|---|---|---|
| Sinematik gelap | gradasi hampir hitam, zarah/nebula WebGL, bloom hanya pada objek | grotesk tebal bersih | push-through, cahaya di hadapan kanta | alat kreatif, gaming, teknologi |
| Poster color-block | bidang warna pepejal besar bertukar setiap babak, tanpa gradasi | display sangat tebal, huruf gergasi terpotong tepi | wipe blok, teks melanggar tepi frame | app pengguna, muzik, acara |
| Editorial cerah | putih/krim, ruang kosong luas, garis nipis | serif display + grotesk kecil | alih halus, garis melukis, kamera tenang | produktiviti, kewangan, SaaS |
| Kertas & cetakan | tekstur kertas, potongan kolaj, cop, pita pelekat | tulisan tangan + serif | benda terbang kemudian mendarat, sudut condong | pendidikan, komuniti, makanan |
| Retro / analog | warna pudar, grain, garis imbasan, bingkai VHS | geometri 70–90-an | glitch terkawal, zum kasar, freeze | nostalgia, muzik, hiburan |
| Brutalis mono | hitam-putih, grid keras, kotak bergaris | monospace + kondensasi | cut keras, blok beralih, kursor berkelip | developer tools, teknikal |
| Pastel ceria | pastel bertindan, bentuk bulat besar | rounded sans tebal | melantun elastik, bentuk mekar | kanak-kanak, kesihatan, gaya hidup |
| Mewah gelap | hitam + emas/gangsa, bayang lembut, kilauan | serif tinggi berjarak lebar | gerakan perlahan, sinar menyapu, kedalaman | fesyen, automotif, hartanah |
| Flat pop berfoto | neutral cerah bersilih ganti dengan medan warna jenama pengguna yang pepejal; bentuk flat dan pelekat terbitan geometri logo pengguna + ilustrasi 3D lembut | sans geometri membulat tebal + perkataan gergasi terpotong tepi | foto orang potongan pop dari bawah, pelekat meletup elastik, medan warna menyapu/snap pada rentak | app pengguna, fintech, e-dagang, jenama anak muda |
| Grainy gradient | asas gelap/warna dalam; bentuk bergradien tepu 2–3 warna yang bercahaya dari dalam; butiran halus di seluruh frame | grotesk bersih kecil, atau display tebal minimum | lapisan bentuk membuka/berputar perlahan, kamera menembusi lubang bentuk, bebola cahaya pemandu | tech, AI, muzik, fintech, pelancaran kreatif |

Dua opener berturut-turut menggunakan baris jadual yang sama = tanda bahaya;
pilih baris lain atau gabungkan dua baris dengan cara yang belum digunakan.

## Hukum #4 — Teks hidup, latar tunduk

Dua opener dengan rig yang sama boleh berakhir sangat baik atau sangat buruk
semata-mata kerana tipografi dan kontrasnya. Yang buruk: setiap tajuk HURUF BESAR
SEMUA berat 800 di tengah, masuk dengan cara yang sama, di atas medan cahaya
putih yang lebih terang daripada hurufnya. Yang baik: sentence case berat
500, penekanan pada kata kunci (cth. pill + bintang — itu tandatangan
satu projek, bukan peraturan; sorotan perkataan sendiri pilihan), tanda baca
hanya jika perlu, saiz/arah/
kedudukan bersilih ganti, latar tenang di bawah teks, latar bertukar mengikut
segmen. Resipi lengkap dengan kod: `techniques.md`
bahagian 1 dan 1b. Ringkasnya:

- Sentence case berat 500–600. Huruf besar-tebal hanya untuk satu babak penekanan.
- Tajuk, dakwaan, dan frasa pendek DEFAULT TANPA TITIK — terutama frasa ≤ 4 perkataan
  dan ayat satu baris. Tanda baca hanya jika mengubah makna atau irama: `?`
  untuk soalan sebenar, titik untuk gaya dua ayat pendek berturut-turut
  yang disengajakan, `!` sangat jarang. Gaya tanda baca diputuskan sekali dalam style
  brief dan konsisten; jika digunakan, ia elemen berasingan yang muncul terakhir.
- Sorotan perkataan (pill, garis bawah, marker, kotak, warna, coretan) PILIHAN dan
  diputuskan dalam style brief. Tanpa sorotan pun ayat tetap ada penekanan:
  perkataan demi perkataan daripada malap ke penuh, saiz/berat, jeda, atau objek (ikon,
  UI) yang berdiri di sebelah perkataan. Jika digunakan: satu bentuk per video,
  tidak wajib pada setiap ayat, berbeza daripada projek lain; perhiasan hanya jika
  diterbitkan daripada bentuk jenama.
- Dua babak berturut-turut tidak boleh sama dalam saiz, arah masuk, dan
  kedudukan teks.
- Di POKET TEKS (bukan seluruh frame), latar mesti GELAP (≤ 25 %
  luminance) atau CERAH (≥ 80 %), tidak pernah "sederhana sibuk". Di luar
  poket, latar justeru mesti kaya: gradien, cahaya, tekstur (§7d) — flat
  satu warna ditolak. Mana-mana elemen latar (zarah, bentuk,
  tekstur, garis): warna daripada sisi gelap palet, opacity ≤ .35 dalam poket
  teks, ≤ 40 elemen cerah kelihatan.
- Pertimbangkan selang-seli gelap–cerah jika segmennya memang bertukar
  mood; bukan kewajipan mekanikal.

## Aliran kerja

0. **Kenali jenisnya** (jadual "Jenis kerja"). Explainer → buka
   `references/explainer.md` dan ikut "Langkah sifar" di sana: SATU
   soalan berisi gaya (lima pilihan + cadangan), nisbah, tempoh,
   suara, serta had tempoh. Jenis lain → teruskan; tanya hanya perkara yang
   memang tidak dapat diterbitkan daripada brief (nisbah, tempoh, ada
   muzik/VO atau tidak), dalam satu soalan.
0b. **Tulis style brief** (Hukum #3) dan tunjukkan bersama rundown. Tanpa
   style brief yang diluluskan, jangan menyentuh kod.
1. **Serap rujukan & sumber jenama.** Minta tangkapan skrin/potongan video
   rujukan jika ada; petakan per shot (tempoh, gerakan, jenis transisi,
   urutan perhatian) — hanya RENTAKNYA, bukan kulitnya (Hukum #3). Warna, logo
   (path vektor ASAL, jangan lukis semula), fon, dan dakwaan ciri diambil
   daripada sumber rasmi PRODUK yang sedang dibuat — bukan daripada rujukan, bukan
   daripada projek lain, bukan rekaan.
2. **Tulis rundown daripada konsep yang dipilih** — jadual `saat | babak |
   ayat | visual`. Bilangan dan jenis babak mengikut konsep
   (`references/opener-konsep.md`), bukan corak hook → ciri → ciri → janji →
   logo → CTA. Jumlah 25–40 saat. Minta kelulusan pengguna atas rundown ini
   sebelum menulis kod; merombak rundown murah, merombak kod mahal.
3. **Scaffold seni bina.** Opener/promo/bumper/typography: salin
   `assets/starter-opener.html` (stage 1920×1080, rig kamera `#world`, scene
   Three.js ber-state, helper timeline) kemudian SEGERA tukar token warna, fon,
   dan bahasa latarnya mengikut style brief — starter sengaja kelabu. Explainer: salin starter mengikut gaya —
   `starter-explainer-kartun/-jurnalisme/-katalog/-sketsa.html` (mod
   kolaj: kamera into/settle/look/home di atas cutout/foto, say/unsay per
   perkataan, draw anotasi, push-through antara babak) atau
   `starter-explainer.html` (aksi berterusan: dunia mengalir, hero, objek
   dunia, view peta, whip). Semuanya sudah autoplay + loop tanpa player. Struktur multi-fail dan
   penjelasan setiap keputusan ada dalam `references/architecture.md`.
4. **Bina babak satu demi satu** dengan resipi dalam
   `references/techniques.md` (split per huruf + motion blur berarah,
   pan 3D per perkataan, menu transisi, mockup UI). Resipi ialah perkakas, bukan
   senarai beli-belah: guna hanya yang dituntut konsep.
5. **Sahkan VISUAL, bukan sekadar "kod berjalan".** Anda tidak dapat menonton
   video; anda hanya dapat melihat FRAME. Tangkap 6–20 saat kunci (awal
   setiap babak, ketika teks muncul, transisi) dengan `scripts/snap.mjs`
   (puppeteer, buka `file://`, tanpa pelayan), susun menjadi contact sheet, dan
   nilai seperti pengarah: teks terpotong? bertindih? teks muncul
   sebelum kamera selesai? masih terasa slide? Baiki, tangkap semula.
   JANGAN render semua frame untuk menyemak — itu beribu gambar dan bukan
   pengesahan; render penuh hanya untuk export MP4 (langkah 6) jika pengguna
   memintanya. Tanpa Node: buka `?debug=1`, scrub secara manual, tangkapan skrin.
6. **Serahkan sebagai SATU `index.html` yang boleh diklik dua kali.** Output
   akhir tidak boleh memerlukan pelayan/Node: CSS dan JS ditulis INLINE dalam
   fail (module lokal `<script type="module" src="…">` disekat CORS apabila
   dibuka melalui `file://`, module inline tidak), pustaka daripada CDN, aset
   (ikon/gambar) relatif dalam folder yang sama. Pelayan no-cache
   (`scripts/serve.py`) hanya alat KERJA semasa menyunting, bukan syarat
   menonton. Tanpa player di skrin (lihat "Player"); sebut `?debug=1`
   untuk scrub. **Export MP4**: `python3 scripts/render_mp4.py <folder-projek>`
   merender setiap frame melalui Chrome headless kemudian ffmpeg menggabungkan gambar +
   suara (`AUDIO_PLAN`) — bebas frame drop. Render `--sampai 8` dahulu untuk semak,
   render penuh selepas pengguna bersetuju. Bukan alat semakan visual (itu snap/`?debug=1`).

7. **Suara (VO + kesan bunyi, muzik jika diminta)** — connector ElevenLabs disambungkan
   (Customize → Connectors → cari ElevenLabs → Connect → log masuk) ATAU API key disimpan
   pengguna dalam `.env` melalui Terminal (`scripts/suara_api.py kunci`; jangan sekali-kali
   minta kunci dalam sembang). Muzik hanya melalui API key. Skrip → suara
   SEBELUM langkah 3, timeline mengikut tempoh VO, isi `window.AUDIO_PLAN`
   (`references/suara-elevenlabs.md`). Tidak disambungkan / pengguna merakam sendiri:
   mesej penutup memuatkan skrip VO lengkap dan ajakan menghantar audionya untuk
   disinkronkan (`references/explainer.md` → "Penyerahan").

## Senarai semak sebelum menyerahkan

- [ ] Style brief (tema, palet daripada jenama, fon display berkarakter, satu
      bahasa latar, tandatangan gerakan, detik istimewa) ditulis dan diluluskan
      SEBELUM kod
- [ ] Tiada sisa placeholder starter (kelabu, fon sistem, nebula jika
      arah gayanya lain) dan tiada kulit rujukan yang disalin (palet,
      fon, tekstur, susun atur, ayat)
- [ ] Berbeza daripada opener/promo sebelumnya: sekurang-kurangnya tiga daripada palet, fon,
      bahasa latar, tandatangan gerakan
- [ ] Opener/promo: tiga calon konsep ditulis dan satu dipilih; cap jari
      struktur tertulis dan berbeza daripada opener sebelumnya; paling banyak dua
      komponen kanonik (teks zum → keluar kiri, tiga tile, input ditaip,
      push-through, light leak, logo + CTA di tengah), masing-masing dituntut
      konsep (`references/opener-konsep.md`); tidak menyalin contoh konsep
      (pembuka/penutup berbeza daripada contohnya, ≤ 1 detik ✦ yang ditransformasi,
      palet dan bentuk daripada jenama pengguna)
- [ ] App/SaaS: sekurang-kurangnya satu babak UI hidup — dipasang, digunakan, menghasilkan —
      daripada komponen produk pengguna, bukan tangkapan skrin pegun yang di-zum
      (`references/opener-konsep.md` bahagian animasi UI); jika demo terasa
      statik, klik penting diikuti kamera (dekat → klik → mundur/alih),
      bukan pada setiap klik (`techniques.md` §8)
- [ ] Teks hidup (Hukum #4): sentence case berat 500–600, penekanan jelas,
      tanpa titik automatik (tanda baca hanya jika mengubah makna/irama),
      saiz/arah/kedudukan bersilih ganti antara babak;
      huruf besar-tebal hanya dalam satu babak. Sorotan perkataan hanya jika style brief
      memilihnya (bukan automatik pada setiap ayat, bukan pill + bintang
      warisan projek lain)
- [ ] Latar tunduk (Hukum #4): di bawah teks luminance ≤ 25 % atau ≥ 80 %,
      elemen latar malap dan berwarna gelap dalam poket teks; uji grayscale —
      tiada latar secerah huruf
- [ ] Transisi dipilih pada sempadan yang memerlukan; tidak automatik semua
      sempadan diberi kesan atau semua kesan dibuang. Objek penyapu ada makna
      dalam babak; kelajuan, amplitud, dan jeda sudah disemak.
- [ ] Permukaan latar daripada menu §7d: ≥ 2 lapisan (asas + cahaya/tekstur/
      blob), warna daripada palet — tidak flat satu warna, bukan hitam/putih tulen
- [ ] Gaya render objek satu keluarga (§7e), atau pertukarannya dijadikan detik istimewa
- [ ] Opener berfoto: sumber foto dipersetujui pengguna (foto pengguna / generate MCP /
      stok berlesen), wajah rekaan jika di-generate, logo/teks jenama ditambah
      dalam kod, foto dianimasikan (pop, parallax, bekas) — bukan Ken Burns sahaja
- [ ] Jika menggunakan grainy gradient/butiran: butiran masih kelihatan dalam MP4 hasil encode
      dan gradien tidak banding
- [ ] Jika menggunakan video: klip dipasang melalui `clip()` (tanpa `autoplay`/`loop`), dibungkus
      elemen yang dianimasikan, sumbernya dipersetujui pengguna, folder `assets/` disebut semasa
      penyerahan, dan saat yang mengandungi klip sudah ditangkap (`snap.mjs`)
- [ ] Gerakan latar dipilih daripada menu §7c dan BERBEZA daripada projek sebelumnya;
      tiada palang/garis melintas ke sisi kecuali tema kelajuan/
      aliran dan belum digunakan dalam projek sebelumnya
- [ ] Latar bergerak dalam setiap babak (tiada latar pegun); pertukaran warna
      latar boleh bila-bila masa diperlukan asalkan ada pencetus kelihatan
- [ ] Lulus 6 perkara "Larangan struktur" (bukan section yang di-fade, ada
      benang merah visual, ≤ 2 peringkat teks, gerakan setiap saat, transisi
      bervariasi, starter yang betul)
- [ ] Tanpa player di skrin; autoplay; loop; `?debug=1` untuk scrub
- [ ] Opener: satu gagasan utama tanpa timbunan lencana; explainer: satu
      peristiwa boleh memuatkan beberapa beat dan objek yang saling berkaitan.
- [ ] Kamera, cut, dan gerakan objek dipilih mengikut konteks; tiada kewajipan
      menggerakkan kamera pada setiap segmen. Apabila kamera bergerak, seluruh dunia turut bergerak.
- [ ] Tiada hold panjang yang mati: babak tanpa aksi objek yang besar mendapat
      perubahan saiz shot ke elemen (wide ↔ medium close-up ↔ close-up) atau push perlahan;
      nafas kamera sahaja tidak dikira. Label skrin di luar rig, tidak terpotong oleh zum
- [ ] Motion blur berarah pada semua teks masuk/keluar
- [ ] Latar lahir daripada tema (tidak automatik gelap; cerah boleh gradien,
      warna lembut, blok warna, kertas), ada kedalaman (bukan satu warna
      flat), TIDAK lebih sibuk daripada subjek; pertukaran latar diputuskan
      per segmen dalam style brief dan, jika ada, berlaku di sebalik wipe/cut
- [ ] Glow digunakan pada objek (tile, bar, ikon hiasan) — tajuk teks BERSIH
      (putih penuh + drop shadow nipis), kecuali pengguna minta sebaliknya
- [ ] Fon display ≠ fon mockup UI; mockup menggunakan fon asal produk
      (konsep dakwaan → cara → hasil: seluruh teks menggunakan fon UI produk)
- [ ] Sifar penggunaan `Date.now()` / `Math.random()` pada laluan render
- [ ] Sudah ditangkap pada saat kunci (snap.mjs / ?debug=1) dan dilihat dengan
      mata — bukan render penuh; MP4 hanya jika diminta
- [ ] Ada suara? Halaman menahan pada frame awal jika autoplay disekat dan mula
      bersama suara pada gerak isyarat pertama — tidak pernah mula tanpa suara; tanpa
      fail pelancar (`.cmd`/`.bat`)
- [ ] Explainer kolaj: kamera ada koreografi (close-up → meluncur → zum
      keluar), bukan hanya elemen in/out — lihat explainer.md "Kamera explainer".
      Kartun pentas: tiada frame dengan zum < 1,08; kamera hanya
      bergerak di dalam pentas; antara pentas cut atau alih 96/72 px
- [ ] Kartun pentas: sendi diputar melalui proxy transform manual (tiada
      `transformOrigin`/`rotation` GSAP pada sendi, tiada tween `x/y`
      pada kumpulan ber-`translate`); setiap pentas ≥10 benda bergerak; sifar
      kapsyen; kepala raster ada varian kelip + ekspresi
- [ ] Binaan melalui bridge AE: CAM di-sifar-kan sebelum parenting, semua layer dunia
      ber-parent ke CAM, layer dibuat belakang → depan, keyframe bahagian badan
      dalam ruang induk, contact sheet setiap pentas + master sudah dilihat,
      mesej penutup memuatkan Ctrl+S + padam comp ujian + arahan aerender
      (`references/ae-bridge-higgsfield.md`)
- [ ] Suara: `vo-script.md` disimpan (skrip + suara/id/model); VO & kesan bunyi dibuat
      SEBELUM animasi dan timeline mengikut tempohnya; semua fail dalam
      `assets/audio/`; `AUDIO_PLAN` terisi; muzik hanya jika diminta, melalui API key
      (`references/suara-elevenlabs.md` §9); kunci API tidak pernah ditampal dalam
      sembang, dibaca, atau dicetak. Tanpa ElevenLabs: mesej penutup memuatkan
      skrip VO lengkap + ajakan menghantar audio untuk disinkronkan
- [ ] Revisi 1 ayat: hanya sasaran yang diubah, saat yang berubah ditangkap semula,
      perubahan dilaporkan dalam satu ayat
- [ ] MP4: render semakan `--sampai 8` sebelum render penuh; hasil ada trek audio jika
      `AUDIO_PLAN` berisi
- [ ] Explainer: gaya, nisbah, tempoh, dan suara sudah ditanya dalam SATU
      soalan (kecuali yang sudah disebut pengguna) sebelum menulis kod;
      tempoh mengikut brief/VO; bilangan babak mengikut konteks, bukan tempoh ÷ 6
- [ ] Nisbah default 16:9 / mengikut skrin; 9:16 hanya jika diminta. Tanpa
      sari kata/kapsyen kecuali diminta. Susun atur rujukan (panel, sari kata)
      tidak disalin — hanya prinsipnya
- [ ] Explainer topik aksi/kelajuan: satu subjek hadir dari awal sehingga
      akhir, latar terus mengalir, angka hidup dalam dunia (subjek
      melintas di hadapannya) — lihat explainer.md "Gaya kelima: aksi berterusan"
- [ ] Sudut pandang bertukar: tiada tiga babak berturut-turut dengan
      sudut yang sama; setiap fakta dapat instrumennya (speedometer, peta,
      profil ketinggian, perlumbaan peta, dalaman, pandangan hadapan) — lihat
      explainer.md "Sudut pandang WAJIB bertukar"; kamera bernafas
- [ ] Tiada teks di bawah 30 px pada pentas 1080 (body ≥ 44, label ≥ 34,
      kredit ≥ 30) — ditonton di telefon; teks hantu & anotasi bervariasi, bukan
      sentiasa outline / bulatan putus-putus
- [ ] Explainer: setiap orang/syarikat/tempat/produk yang DISEBUT dipaparkan
      fotonya dalam babak itu (lihat explainer.md → "Entiti yang disebut")
- [ ] `index.html` terbuka terus melalui `file://` (klik dua kali) tanpa
      pelayan — CSS/JS inline, tiada `src` module lokal
- [ ] Angka yang berubah setiap frame (jam, counter) menggunakan
      `font-variant-numeric:tabular-nums` + `min-width` supaya bekasnya
      tidak berubah lebar

## Perangkap yang sudah memakan korban

Butiran dan pembetulannya di `references/techniques.md` bahagian "Perangkap":
bloom threshold rendah → skrin putih; nebula additive → bertindan melalui bloom;
selector CSS yang lebih spesifik mengalahkan keadaan awal `opacity:0` → elemen
muncul mendahului animasinya; module JS di-cache pelayar → suntingan "tak
berkesan" (guna pelayan `Cache-Control: no-store`); objek 3D leper diputar
penuh pada paksi Y → jadi sebatang garis (goyangkan, jangan putar penuh);
kotak penapis SVG default memotong hujung blur (lebarkan `x/y/width/height`).

## After Effects — terus melalui bridge Higgsfield

Jika After Effects sudah terbuka, MCP bridge `ae_*` Higgsfield disambungkan, dan pengguna
meminta animasi/explainer dibina dalam AE, bina terus melalui arahan bridge. Baca
`references/ae-bridge-higgsfield.md`: rangka comp melalui satu Lottie kecil, null
`CAM` per pentas (anchor & position di-sifar-kan SEBELUM parenting), ilustrasi
daripada SVG-kod → PNG 2× (`scripts/ae/bridge/aset-svg.py` + `svg2png.cjs`), watak
sebagai shape asli AE bersendi (`scripts/ae/bridge/rig-tokoh.py`, ±90 op per watak),
keyframe bahagian badan dalam ruang induk, pengesahan melalui contact sheet (relay
jika r2.dev disekat). Hukum kartun pentas tetap terpakai sepenuhnya. Bridge tidak
dapat menyimpan/merender dan tidak dapat menyusun semula urutan layer — nyatakan itu dan
buat layer dari belakang ke hadapan. Binaan 10 pentas ≈ 1 jam, 0 kredit.

## Kandungan pakej

| Fail | Bila dibaca |
|---|---|
| `references/suara-elevenlabs.md` | SETIAP video bersuara: pilih laluan (connector / API key), keselamatan kunci, skrip VO, pilih suara, jimat kuota, kesan bunyi, muzik latar, simpan fail, AUDIO_PLAN, render bersuara |
| `scripts/suara_api.py` | LALUAN API KEY (Python 3, tanpa pip): `kunci` (pengguna simpan kunci dalam Terminal), `semak`, `senarai-suara`, `vo --skrip vo-script.md --babak 1`, `sfx`, `muzik`, `transkrip`; kunci tidak pernah dicetak |
| `scripts/render_mp4.py` | EXPORT MP4 bersuara (Python 3 + Chrome + ffmpeg, tanpa Node): `--sampai N` untuk semakan, `--fps`, `--out`; menyemak bingkai = DUR × fps dan audio = DUR selepas render (gagal → `-gagal.mp4`); render serentak selamat |
| `references/kartun-panggung.md` | KARTUN PENTAS: satu pentas per babak, kamera ≥1,08, cut/alih 96 px, rig sendi + transform manual, kepala raster + ekspresi lokal, sifar kapsyen, palet flat |
| `assets/starter-explainer-panggung.html` | EXPLAINER kartun pentas: sistem pentas + kamera per pentas, `J()` sendi, `character()` (kepala vektor atau raster), whoosh 96 px, contoh dua pentas |
| `scripts/kepala-ekspresi.py` | kepala hasil generate → varian gembira/cemas/terkejut + kelip, dibuat secara lokal (pengesanan anak mata & mulut) |
| `references/ae-bridge-higgsfield.md` | BRIDGE: membina kartun pentas terus dalam AE melalui MCP Higgsfield — had bridge, perangkap (null 960,540; parent ke CAM berkeyframe; reorder rosak), seni bina CAM per pentas, rig native, relay contact sheet, penyerahan |
| `scripts/ae/bridge/aset-svg.py`, `svg2png.cjs`, `rig-tokoh.py` | BRIDGE: aset ilustrasi daripada kod → SVG + manifest → PNG 2× (puppeteer); penjana ±90 op `ae_batch` untuk satu watak bersendi |
| `references/anti-ppt.md` | sebelum mereka bentuk babak |
| `references/opener-konsep.md` | OPENER/PROMO sebelum rundown: tiga calon konsep, menu 19 konsep (termasuk lari berganti benda, pameran sistem jenama, dakwaan → cara → hasil, ekosistem UI hidup, pop flat berfoto, menembusi bentuk bergradien, dan lawatan produk berselang dakwaan, semuanya diterbitkan daripada perkhidmatan/aset/produk jenama), panduan susun atur-warna-rentak, panduan animasi UI untuk app/SaaS, panduan foto dalam opener (input pengguna / generate melalui MCP), menu ciri, pembuka, penutup, transisi tanpa cut yang dibawa objek, cap jari struktur — mencegah rangka templat |
| `references/explainer.md` | jika yang diminta explainer/video penerangan (kartun+VO, jurnalisme visual foto, katalog putih, lakaran vintaj, atau aksi berterusan; default 16:9, 9:16 hanya jika diminta) |
| `references/architecture.md` | semasa scaffold / perlu sebab di sebalik struktur |
| `references/techniques.md` | semasa membina babak & kesan (termasuk saiz shot §3b, grainy gradient §7d, menu gaya render objek §7e, dan video sebagai layer footage §9b) |
| `references/roadmap.md` | semasa membangunkan skill ini dengan lebih lanjut |
| `assets/starter-opener.html` | titik mula OPENER/promo — seni bina + perkakas (8 pintu teks, transisi pilihan); SENGAJA tanpa urutan babak contoh, rangka daripada `opener-konsep.md` |
| `assets/starter-explainer.html` | EXPLAINER gaya aksi berterusan (vektor): mod aliran (strip + hero + objek dunia) + view peta + whip + contoh mod kolaj |
| `assets/starter-explainer-kartun.html` | EXPLAINER kartun kolaj: kertas krim + grain + kotoran, cutout ilustrasi, Bricolage + Caveat, pill warna |
| `assets/starter-explainer-jurnalisme.html` | EXPLAINER jurnalisme visual: hitam + grain, foto asli + tag sumber, Barlow Condensed + Plex Mono, highlighter kuning/merah, anotasi putus-putus |
| `assets/starter-explainer-katalog.html` | EXPLAINER katalog putih: grid samar, cutout foto, Archivo Black + Caveat + Inter, highlighter kuning |
| `assets/starter-explainer-sketsa.html` | EXPLAINER lakaran vintaj: kertas sepia (tekstur CSS), cutout ukiran multiply, Playfair + Garamond + Cinzel, karat & emas |
| `scripts/serve.py` | dev server no-cache (pilihan, perlukan Python; hanya jika menggunakan module lokal) |
| `scripts/snap.mjs` | PENGESAHAN: tangkap saat kunci → contact sheet (pilihan, perlukan Node + puppeteer) |
| `scripts/vo-pauses.html` | pengesanan jeda VO dalam pelayar (pengganti ffmpeg silencedetect, tanpa pemasangan) |
| `scripts/export-frames.mjs` | EXPORT alternatif tanpa audio: render semua frame → PNG → MP4 (perlukan Node + puppeteer + ffmpeg) |
