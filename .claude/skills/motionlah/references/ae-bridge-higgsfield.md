# After Effects melalui bridge Higgsfield — membina kartun pentas terus dalam AE

Dibaca apabila pengguna sudah membuka projek After Effects dan bridge Higgsfield (MCP `ae_*`)
tersambung, lalu meminta explainer dibina **terus dalam AE**. Angka rujukan daripada satu
build explainer kartun pentas (103 s VO, 10 pentas, 20 watak bersendi, 96 aset
PNG): ±67 minit dari comp master hingga contact sheet terakhir, ±100 panggilan tool AE,
0 kredit Higgsfield. Hukum gaya tetap daripada `kartun-panggung.md`; dokumen ini hanya
tentang CARA membinanya melalui bridge.

## Apa yang boleh dan tidak boleh dilakukan bridge

| Boleh | Tidak boleh (dan jalan keluarnya) |
|---|---|
| `ae_build_scene_from_lottie` mencipta comp + precomp + layer shape ringkas sekali gus | Lottie besar (>~60 KB) — pecahkan: Lottie hanya untuk **rangka**, isi melalui op atomik |
| `ae_batch` menjalankan berpuluh op (`add_shape_layer`, `add_null_layer`, `import_image`, `modify_layer`, `set_keyframes`, `set_expression`) dalam satu panggilan | `apply_gradient`, `get_layer_info`, `export_frame` di dalam batch → seluruh batch error; panggil secara standalone |
| `add_shape_layer` rectangle (dengan `roundness`) dan ellipse, warna `{r,g,b}` 0–1 | Path/poligon/bintang, stroke, gradient pada shape → lukis sebagai SVG di luar, render ke PNG, import |
| `ae_import_image` PNG/JPG/WAV (WAV memberi amaran "hidden property" yang tidak berbahaya) | SVG ("invalid file type"); fail dalam folder sementara/maya milik aplikasi agent sering tidak kelihatan oleh AE → salin aset dahulu ke folder biasa (cth. `C:/aset-ae/`) |
| `ae_apply_gradient` Gradient Ramp 2 stop / 4-Color pada shape statik (langit) | Gradient pada layer berkeyframe; gradient di dalam batch |
| `set_expression` pada Position/Scale/Rotation/Opacity/Anchor | Expression pada properti kesan atau path; `ae_reorder_layers` sentiasa "layer not found" → **susunan tindan = susunan penciptaan**, cipta dari belakang ke depan |
| `ae_export_contact_sheet` (5–8 masa) dan `ae_export_frame` → URL r2.dev | Melihat URL r2.dev jika disekat dalam rangkaian anda → relay: `media_import_url(url)` di MCP Higgsfield → `curl https://d2ol7oe51mr4n9.cloudfront.net/<user>/<media_id>.png` → Read. Relay kadang-kadang gagal ("Something went wrong"); export semula, URL baharu biasanya lepas |
| `ae_get_layer_info`, `ae_list_layers`, `ae_list_compositions` untuk mengesahkan angka | Menyimpan projek, merender, memadam comp. Pengguna mesti **Ctrl+S**; MP4 melalui Render Queue atau `aerender.exe` |

Perangkap bridge yang paling kerap berlaku:

1. **Null baharu lahir di (960,540).** `add_null_layer` lalu terus di-parent-kan →
   semua anak yang belum berkeyframe melompat −960,−540. Segera `modify_layer`
   anchorPoint `[0,0]` + position `[0,0]` pada null itu SEBELUM sebarang parenting.
2. **Parenting ke CAM yang sudah berkeyframe** membakar transform CAM ke anak: posisi
   turut beralih, skala turut mengecil. Selepas parent, tetapkan semula position/scale anak
   secara eksplisit (atau parent dahulu, animasikan CAM kemudian).
3. **Keyframe pada layer ber-parent menggunakan ruang induk.** Mata di dalam kepala bukan
   `[932,472]` (comp) tetapi `[-28,-2]` (relatif kepada pusat kepala). Silap ruang = bahagian
   muka tercampak keluar frame.
4. **Batch separa.** Jika satu op gagal dengan `stopOnError:false`, op lain masih
   dilaksanakan; baca `results[i].ok` satu per satu, jangan ulang seluruh batch.
5. **Lottie: posisi anak ditulis dalam ruang comp**, bukan relatif kepada induk; converter juga
   mencipta comp pendua jika nama sama dan membuang gradient/imej/mask/expression.
   `ip/op/st` pada layer precomp diterjemah dengan betul — gunakan itu untuk timing master.
6. **Contact sheet di dalam precomp yang di-zoom master kelihatan kabur** → kamera bukan pada
   layer precomp master, tetapi null `CAM` di dalam setiap pentas.

## Seni bina yang terbukti

```
# <judul>                     comp master 1920×1080 30fps, durasi = VO
├─ VO (wav)                   saat 0
└─ > P01 … > P10              layer precomp, ip/op dari jeda VO, st = ip (lokal mula 0)
     ### P01 <nama pentas>    precomp, durasi = segmen + 0,6 s (P04 +8 s jika digunakan semula sebagai penutup)
     ├─ langit                rect sebesar comp dari Lottie → ae_apply_gradient
     ├─ CAM                   null, anchor [0,0] pos [0,0]; SEMUA layer dunia di-parent ke sini
     ├─ bukit, tanah, …       PNG 2× dari SVG, scale 50, anchor dari manifest, pos = pivot comp
     ├─ <watak> ROOT + 29 bahagian   shape asli AE (lihat rig)
     └─ lapisan gelap/pagi/api  PNG/rect overlay, dicipta TERAKHIR (paling atas), opacity berkeyframe
```

**Kamera = null CAM.** Untuk melihat titik (x,y) pada zoom z:
`CAM.Position = [960 − x·z, 540 − y·z]`, `CAM.Scale = [100z, 100z]`. Keyframe dengan
`influence` 50–75 untuk ease. Zoom tidak pernah < 1,08 (Hukum 1 kartun pentas).

**Comp digunakan semula sebagai pentas lain** (penutup menggunakan pentas unggun api):
layer precomp kedua dalam master dengan `st` = ip − masa_lokal_mula; animasi bahagian
penutup diletakkan pada masa lokal itu (contoh: 13 s), dipisahkan daripada babak pertama dengan
keyframe hold berganda (12,93 → 12,967) supaya tiada interpolasi antara babak.

**Aksen anjak 96 px** (sekali sahaja, pertukaran zaman): keyframe Position layer precomp dalam
master — P08 960→864 (0,3 s, influence 70→10), P09 1056→960 (0,4 s, influence 10→80);
tambah Scale 100→111 dan 111→100 pada masa yang sama supaya tepi comp tidak terbuka.

## Aliran kerja

0. Rundown setiap pentas dikunci kepada jeda VO (`vo-pauses.html` atau `ffmpeg silencedetect`),
   serta senarai kamera setiap pentas `(t, x, y, z)`. Style brief kartun pentas masih wajib.
1. **Rangka melalui satu Lottie kecil**: comp master + setiap precomp hanya mengandungi layer
   `langit`, layer precomp dalam master dengan `ip/op/st`. Import WAV VO ke master.
2. **Aset ilustrasi daripada kod** (`scripts/ae/bridge/aset-svg.py`): setiap aset = satu
   fungsi melukis (rect/ellipse/path halus) dalam koordinat lokal dengan pivot yang
   ditentukan; skrip menulis SVG + `manifest.json` yang mengandungi `png, pos, anchor(px 2×),
   scale 50`. Render semuanya dengan `node scripts/ae/bridge/svg2png.cjs <folder>`
   (puppeteer, PNG lutsinar sebesar SVG 2×). Lukis mengikut zon kamera: yang di
   luar zoom ≥1,08 tidak perlu dilukis.
3. **Setiap pentas, satu `ae_batch`** mengikut susunan belakang → depan:
   `add_null_layer CAM` → `modify_layer` CAM anchor/pos 0 → `import_image` + `modify_layer`
   (anchor, position, scale 50, opacity awal) bagi setiap aset → `modify_layer parentLayerName:"CAM"`
   untuk semua → `set_keyframes` kamera & aset → `set_expression` gerak idle.
   `ae_apply_gradient` langit dipanggil berasingan SEBELUM batch.
4. **Watak**: `python scripts/ae/bridge/rig-tokoh.py "<comp>" <prefix> <x> <gy> <skala> [varian]`
   mencetak ±90 op; tambah `modify_layer <prefix> ROOT parentLayerName CAM` dan tetapkan
   semula ROOT position/scale (perangkap 2). Hantar sebagai satu `ae_batch` bagi setiap watak
   (±15 KB). Selepas rig siap, batch kedua mengandungi pose/aksi + expression idle.
5. **Sahkan setiap pentas** dengan `ae_export_contact_sheet` 5–8 masa kunci → relay
   → lihat. Semak: rig utuh (sendi tidak tertanggal), latar tidak beralih (perangkap 1–2),
   overlay di atas, ≥10 benda bergerak. Akhir sekali contact sheet **master** pada satu masa
   bagi setiap pentas + masa transisi.
6. **Penyerahan**: minta pengguna Ctrl+S (bridge tidak boleh menyimpan), padam comp ujian,
   render melalui Render Queue atau
   `"C:/Program Files/Adobe/Adobe After Effects 2026/Support Files/aerender.exe" -project … -comp "# …" -output ….mp4`.
   Nyatakan kompromi yang tinggal (contoh: susunan layer yang tidak dapat disusun semula).

## Rig watak native (`rig-tokoh.py`)

Corak yang terbukti: **cipta shape pada posisi comp → `modify_layer` anchor = titik sendi
(koordinat layer, relatif kepada pusat bentuk) + position = titik sendi (comp) → parent**.
Parenting "melompat" mengekalkan rupa, dan Rotation berputar tepat pada sendi.

```
<p> ROOT (null, pelvis = gy − 214s, anchor [50,50])
├─ paha-L/R (anchor [0,−52s], sendi pinggul ±24s) → betis (lutut gy−112s) → kaki (mata kaki gy−16s)
└─ torso (anchor [0,76s], sendi pelvis)
   ├─ lengan-L/R (bahu ±52s, gy−340s) → lenganbawah (siku gy−262s) → tangan (pergelangan gy−190s)
   ├─ tunik-rumbai, leher
   └─ kepala (anchor [0,72s], leher gy−398s)
      └─ telinga, rambut-1..5, janggut (varian utama/anggota3), mata-L/R, alis-L/R, hidung, mulut
```

Susunan penciptaan = susunan tindan: kaki belakang (R) → lengan belakang (R) → torso →
kepala + muka → lengan depan (L). Skala 0,75 (jauh), 0,85–0,9 (pentas biasa), 1,15–1,4
(close-up). Varian kulit/tunik/rambut dalam `VAR`; jangan tambah varian dengan nama
jenama/tokoh sebenar.

Angka expression/aksi yang digunakan (semuanya deterministik daripada `time`):

| Gerak | Expression / keyframe |
|---|---|
| Nafas | torso Scale `[value[0], value[1]*(1+Math.sin(time*2.4)*0.015)]` (fasa berbeza setiap watak) |
| Kerdip | mata Scale `var c=(time+0.4)%3.3; c<0.12?[value[0],value[1]*0.1]:value` |
| Jalan (digate) | paha `value ± sin((time−t0)*11)*24`, betis `max(0, ±sin(…−1))*20`, lengan bertentangan `*18`, ROOT y `−abs(sin)*6` — hanya dalam `t0<time<t1` |
| Lompat | ROOT Position 3× (0,25 s turun-naik 55 px), paha `−abs(sin(π·2t))*25`, betis `+35` |
| Baling melengkung | lengan Rotation 0 → −20 (ancang) → 110 (lepas, influence 30) → 0; benda: 3 keyframe Position (tangan → puncak → tangan penerima) + Rotation 540–720 |
| Melambai | lengan Rotation −150 ↔ −120 setiap 0,3 s |
| Memeluk/cemas | lengan-R −35, lenganbawah-R −60, lengan-L −70, lenganbawah-L −40; alis ±15; mulut Scale `[70,60]` |
| Terkejut/gembira | mulut Scale `[130,260]` dalam 0,03 s; mata Position beralih ±10 dalam ruang kepala |
| Tidur | ROOT Rotation −90 (cut, hold berganda), mata Scale `[110,12]`, nafas 1,6 Hz amplitud 0,03 |
| Api | lidah api Scale `1+sin(time*13..21)*0.07..0.18`, Rotation `sin(time*8..10)*4..5`; cahaya api PNG opacity 30, Scale bernafas 3 % |
| Lalat/bintang/semak | Position `sin/cos` amplitud 30–80 px; bintang Opacity `value*(0.85+sin(time*2.3)*0.15)`; semak Rotation `sin(time*1.7)*2` |

## Yang dikompromikan pada build ini (beritahu pengguna di awal)

- Susunan layer mengikut susunan penciptaan; benda yang mesti melintas DI DEPAN watak
  mesti dicipta selepas watak, atau dicipta semula.
- Aset ilustrasi berupa PNG raster; menukar warna/bentuk = edit skrip SVG, render
  semula, tukar footage. Watak tetap vektor dan boleh diedit sepenuhnya dalam AE.
- Tanpa motion blur, tanpa kesan selain Gradient Ramp; blur/glow ditambah pengguna dalam AE.
- Setiap watak = ±15 KB teks arahan yang mesti ditulis penuh (bridge tidak membaca
  fail op); 20 watak ≈ 300 KB. Ini penyumbang masa terbesar, bukan latensi bridge
  (purata `ae_batch` 6,5 s, contact sheet 12 s, relay 7 s).

## Senarai semak bridge

- [ ] CAM: anchor `[0,0]`, position `[0,0]` sebelum ada anak; kamera hanya pada CAM,
      layer precomp master diam (kecuali aksen anjak 96 px)
- [ ] Semua layer dunia ber-parent ke CAM; selepas parent, posisi/skala aset disemak
      melalui `ae_get_layer_info` (tanah mesti `[0,0]`, scale `[50,50]`)
- [ ] Susunan penciptaan: langit → latar jauh → tanah → prop → watak → benda yang
      dibaling → overlay cahaya/malam
- [ ] Keyframe bahagian badan dalam ruang induk; hold berganda (Δ1 frame) untuk cut di dalam
      pentas yang digunakan semula
- [ ] Contact sheet setiap pentas dilihat dengan mata (melalui relay jika r2 disekat), kemudian
      contact sheet master satu masa bagi setiap pentas
- [ ] `apply_gradient` / `get_layer_info` / `export_*` tidak pernah di dalam `ae_batch`
- [ ] Mesej penutup: Ctrl+S, padam comp ujian, arahan `aerender`, senarai kompromi
