# Roadmap — dokumen pembangunan skill ini

Ditulis supaya sesiapa sahaja (manusia atau AI) yang membuka skill ini kelak
tahu dari mana ia datang, apa yang sudah terbukti, dan ke mana hala tuju
penambahbaikannya.

## Prinsip penyusunan

Hukum-hukum dalam `anti-ppt.md` dan resipi dalam `techniques.md` bermula daripada satu
masalah: hasil yang terasa seperti pembentangan. Prinsip penyusunannya:
**yang masuk ke dalam skill hanyalah pelajaran yang digeneralisasikan** — bukan
warna, jenama, atau ayat khusus projek asalnya.

## Yang sudah terbukti (jangan berundur dari sini)

- Hukum satu-ayat-satu-objek setiap babak
- Rig kamera `#world` (latar turut di-zoom); push-through hanya apabila bermotivasi
- Pan 3D setiap perkataan sebagai kesan istimewa yang dijatahkan
- Motion blur berarah melalui SVG filter
- Determinisme penuh → scrub tepat + export frame-by-frame
- Pengesahan visual dengan scrub-screenshot sebelum diserahkan
- Soal siasat sumber jenama asal (vector logo, token warna, dakwaan ciri)

## Hala tuju pembangunan (urutan keutamaan kasar)

1. **Audio sebenar.** Buat masa ini spektrum/beat prosedural (sinus + BPM malar).
   Tambah laluan: muat fail audio → precompute FFT setiap frame (offline, sekali)
   → simpan JSON → playback deterministik tetap terjaga. JANGAN analisis
   masa nyata dalam render loop — itu membunuh determinisme dan export.
2. **Pustaka transisi.** Baru ada push-through, pan 3D, light leak.
   Calon: whip-pan mendatar, roll (putaran rig), rack-focus (blur
   bertukar antara dua layer), match-cut bentuk (bulatan spektrum → ikon
   bulat), zoom-through huruf O/lubang logo.
3. **Menu konsep, bukan templat rundown.** Templat rundown setiap genre
   (cth. hook→ciri→ciri→janji→logo→CTA) cenderung menjadikan semua opener
   berangka sama. Yang dibangunkan ialah menu dalam
   `opener-konsep.md`: tambah konsep baharu daripada projek yang diterima,
   jangan tambah urutan baku.
4. **Starter berbilang fail.** `assets/starter-opener.html` sengaja satu fail supaya
   mudah disalin; sediakan juga versi terpecah (struktur dalam
   `architecture.md`) setelah ekosistem skill menyokong folder templat.
5. **Export lebih lancar.** Alternatif puppeteer: `MediaRecorder` +
   `canvas.captureStream` (laju, kualiti lebih rendah), atau WebCodecs
   `VideoEncoder` (terbaik, perlukan lebih banyak kod). Juga preset ffmpeg untuk
   menegak 1080×1920 (tukar pemalar stage → semua resipi masih jalan).
6. **Kebolehsemakan.** Skrip kecil yang mengambil screenshot secara automatik
   N momen kunci (`tl.time(x)` → capture) dan menyusun contact sheet —
   mempercepat gelung pengesahan visual yang sekarang manual.
7. **Penentukuran selera lanjut.** Kumpulkan lebih banyak pasangan
   gagal→berjaya daripada projek seterusnya ke dalam jadual `anti-ppt.md`.
   Jadual itu aset paling berharga skill ini.

## Antipola yang menggoda tetapi jangan

- **Menjadikan starter berisi kandungan contoh yang terlalu siap** — model akan
  menyalin gayanya mentah-mentah. Starter mesti kosong dari segi kandungan — dan
  kosong dari segi URUTAN: tanpa babak contoh yang rangkanya boleh ditiru.
- **Satu jawapan betul bagi setiap kegagalan.** Jadual gagal → berjaya yang hanya
  mengandungi satu pembetulan menjadi templat baharu. Tulis pembetulan sebagai menu
  (lihat `opener-konsep.md`).
- **Menambah kesan demi kesan.** Setiap kesan baharu mesti lulus ujian: adakah ia
  gerakan kamera / pendedahan makna, atau sekadar gimik? Gimik menjadi lapuk
  dalam hitungan bulan.
- **Menulis MESTI/JANGAN tanpa sebab.** Format skill ini: peraturan + kenapa +
  contoh kegagalannya. Peraturan tanpa cerita akan dilanggar oleh model seterusnya.
- **Mengunci kepada satu library.** GSAP + Three.js ialah pilihan lalai,
  bukan identiti. Prinsipnya (kamera, determinisme, anti-PPT) turut terpakai untuk
  Remotion, Motion One, atau canvas tulen.

## Cara menggunakan skill ini pada AI lain

Folder ini mudah alih: `SKILL.md` + `references/` + `assets/` + `scripts/`
hanyalah markdown, HTML, dan skrip. Untuk AI tanpa sistem skill:
tampal kandungan `SKILL.md` sebagai arahan, lampirkan `anti-ppt.md` +
`techniques.md` semasa sesi reka bentuk, `architecture.md` semasa sesi pengekodan,
dan berikan `starter-opener.html` sebagai titik mula kod.


## Sudah disiapkan

- Explainer: dua gaya (kartun+VO, foto jurnalistik tanpa VO) dalam 9:16 —
  `references/explainer.md`. Belum ada starter khusus explainer; calon
  seterusnya: `assets/starter-explainer.html` (stage 9:16, helper
  say/unsay/photo/draw/cut/tint, syncAudio) supaya tidak perlu menulis semula.
- Deliverable satu fail tanpa pelayan; `seek()` segerak; angka tabular.
