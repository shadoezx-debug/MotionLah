# Kartun pentas — explainer kartun pendidikan flat, satu pentas per babak

Gaya keenam explainer. Angka rujukannya daripada dua jenis video: cerita kartun ±40 saat
dengan satu watak dalam lima persekitaran, dan explainer ±80 saat (7 pentas, 2 watak,
tanpa kapsyen). Kegagalan yang lazim dicatat di bawah kerana model mudah yakin
hasilnya sudah betul.

**Definisi.** Setiap babak ialah *pentas* tersendiri sebesar frame (1920×1080 +
overscan), dilukis vektor, hidup sepenuhnya (≥10 benda bergerak), mempunyai kamera sendiri.
Kamera hanya bergerak **di dalam** pentas (zoom 1,08–1,95, tidak pernah wide).
Antara pentas: **cut**, atau anjak 96 px / 72 px dengan blur ≤10 px. VO membawa
ayat; gambar membawa makna; **tiada kapsyen**.

Bezakan daripada mod lain dalam skill ini:

| | Kartun kolaj (`starter-explainer-kartun`) | Kartun pentas (`starter-explainer-panggung`) |
|---|---|---|
| Dunia | satu kertas besar berisi cutout diam | banyak pentas, setiap pentas satu frame |
| Gerakan utama | kamera menyusuri aset diam | isi pentas beraksi; kamera menemani |
| Pertukaran babak | push-through kamera | cut / anjak 96 px |
| Latar | kertas krim + grain + kesan warna | flat cerah, tanpa tekstur |
| Teks | ayat + pill highlighter | sifar kapsyen; label diegetik sahaja |
| Aset | ilustrasi generate → cutout | vektor dilukis + kepala raster bersendi |

## Hukum 1 — Satu pentas per babak, kamera tidak pernah wide

Pelan kamera projek rujukan: 1,95 → 1,08 · 1,65 → 1,14 → 1,18 · 1,90 → 1,12 → 1,36 ·
1,45 → 1,57 → 1,17. **Tiada satu pun di bawah 1,08.** Watak pada close-up
memenuhi ~55–65 % tinggi frame, pada wide masih ~35 %.

Kegagalan sebenar: dunia dibina sebagai satu peta gergasi (20.000 px) yang
diterokai kamera dengan zoom 0,2–0,7. Semuanya bergerak, tetapi separuh video jadi
miniatur — rumah sebesar ibu jari, tanah kosong 60 % skrin. Itu tetap terasa
seperti "slide dengan gambar kecil di tengah". Pembetulannya bukan tampal-sulam: dunia
mesti dipecahkan menjadi pentas-pentas sebesar frame.

Corak kamera per pentas: **tahan 0,45–0,7 saat → satu gerakan per beat VO → tahan.**
Gerakan yang sah: push-in ke objek (1,12 → 1,45), tilt ke bumbung / ke bawah tanah
dalam pentas yang sengaja dibuat lebih tinggi daripada frame, mengikut subjek
(lompatan: ketinggian kamera mengikut lengkung, framing longgar di udara). Zoom
diinterpolasi logaritmik supaya terasa sekata.

## Hukum 2 — Berterusan di dalam pentas, cut di antaranya

Ayat VO bertukar ≠ pentas bertukar. Selagi hubungan ruang/sebab-akibatnya
masih membantu penonton, kekal di pentas yang sama dan ubah **aksinya**:
dinding terangkat memperlihatkan rak, jarum meter naik, lampu hijau menyala,
tumbuhan tumbuh berturutan. Pindah pentas hanya apabila lokasi, skala, atau cara
menerangkan benar-benar bertukar. Projek rujukan: 39,6 saat = 5 pentas; 81 saat = 7.

Peralihan beraksen hanya pada perpindahan tempat yang sungguh-sungguh (2 daripada 6
pertukaran dalam projek rujukan), selebihnya cut terus. Angka yang terbukti:

```
keluar  0,28 saat offset = -d · q²        (q = 0→1)
cut
masuk   0,42 saat offset = +d · (1-q)³
d = 96 px horizontal atau 72 px vertikal, blur ≤ 10 px pada kontainer,
TANPA scale bump, TANPA garis-garis sapuan tambahan.
```

Offset dikenakan pada rig kamera pentas, bukan dengan menganjak frame yang
sudah di-crop. Jangan terbang merentas dunia 3 saat (naik ke langit, menyelam ke
bawah tanah, zoom keluar) — itu corak "tahan → pan jauh sambil zoom → cut → ulang"
yang meletihkan.

Cut antara pentas **bukan** pelanggaran "Larangan struktur #1" dalam SKILL.md
selagi setiap pentas hidup (isinya beraksi). Yang dilarang ialah gambar statik
yang di-fade.

## Hukum 3 — Setiap pentas ≥10 benda yang bergerak

Bukan hiasan: setiap benda menerangkan tempat, aktiviti, atau hubungan. Contoh
yang terbukti: kipas berputar (`t·100°`), jarum meter bergoyang, lampu status
berdenyut, titik air merambat **mengikut laluan paip** (parametrik
`getPointAtLength`, bukan dash-offset), riak sungai beranjak, asap/wap naik
dengan opacity berkeyframe, debu ditiup, burung melintas, ampaian pakaian bergoyang,
daun pokok bernafas, ayam berjalan dengan kaki bergerak, lampu rak menyala
berturutan lalu berkelip rawak-deterministik, tumbuhan tumbuh lalu layu, rekahan
menjalar (stroke-dashoffset), lapisan tanah bertimbun, aras air turun.

Zarah: **satu tween gerakan + satu tween opacity berkeyframe**
(`keyframes:{opacity:[0,.9,.9,0]}`), kedua-duanya `repeat:-1`. Dua tween opacity
tak terhingga pada elemen yang sama saling menimpa — wapnya tidak pernah muncul.

## Hukum 4 — Rig sendi, bukan gambar utuh

Gambar utuh tidak mempunyai sendi. Hierarki yang terbukti (koordinat tempatan, kaki pada y=0):

```
root (pelvis di 0,-214)
├─ thigh_L/R  translate(±26,-214)   paha 118 → lutut di +102
│  └─ shin     translate(0,102)     betis 108 → buku lali di +96
│     └─ foot  translate(0,96)
└─ torso       translate(0,-214)    badan -152..+8, leher -178..-138
   ├─ arm_R    translate(50,-126)   lengan atas 98 → siku +78    (dilukis SEBELUM badan)
   │  └─ fore  translate(0,78)      lengan bawah 90 → pergelangan +74
   │     └─ hand translate(0,74)
   ├─ arm_L    (sama, -50; dilukis SESUDAH badan)
   └─ head     translate(0,-160)    dagu pada sendi leher, overlap 14 px ke leher
```

Idle yang membuat watak hidup tanpa "melakukan" apa-apa:
badan `±1,1° / 1,7 saat`, kepala `±1,7° / 2,3 saat`, lengan `±1–1,5° / 1,9 saat`,
**kerdipan setiap ≈3,5 saat selama 0,13 saat** (offset per watak supaya tidak serentak).
Berjalan: `step = sin(t·8)`; paha `step·15°`, betis `max(0,step)·18°`, badan
naik-turun `|step|·3–4 px`, **bayang elips di kaki turut beranjak**. Melompat: paha,
betis, lengan, bayang (mengecil di udara) semuanya fungsi satu lengkung `jump(t)`.
Aksi kecil pada setiap ayat: menunjuk (lengan atas 6° → -72° dalam 0,7 saat),
melambai, menimba (lengan -62°/-10° yoyo 0,42 saat + engkol `+=180°`), mengipas
muka (lengan bawah -40° ↔ -70°, 0,35 saat).

Ekspresi = tukar gambar kepala (gembira / cemas / terkejut), bukan morph. Kerdipan =
gambar kepala kedua dengan mata tertutup, opacity 0 → 1 → 0.

Bayang kaki: elips `rx ≈ 72·skala, ry 16, opacity .13`, dilukis **sebelum**
watak, turut bergerak semasa berjalan.

## Hukum 5 — Transform ditulis manual; GSAP tidak boleh menyentuh sendi

Dua perangkap yang paling kerap berlaku:

1. **`transformOrigin` GSAP pada SVG relatif kepada bounding box**, dan bbox kumpulan
   berubah apabila anaknya bergerak. Akibatnya bahu, leher, paksi kipas, kaki ayam
   — semuanya berputar pada titik yang beranjak: kepala kelihatan tercabut, kipas
   melayang keluar daripada paksinya, kaki tertinggal di belakang badan.
2. **Tween `x`/`y` GSAP pada kumpulan yang sudah ada `translate(...)` menimpa
   translate itu** (nilai mutlak, bukan tambahan). Tiang elektrik lenyap, awan
   tidak pernah berpindah.

Penyelesaian (corak null-per-sendi): setiap sendi mempunyai proksi `{tx,ty,x,y,r,sx,sy}` dan
atribut `transform` ditulis sendiri —

```js
function J(el,tx=0,ty=0){const j={el,tx,ty,x:0,y:0,r:0,sx:1,sy:1,
  apply(){el.setAttribute('transform',
    `translate(${j.tx+j.x},${j.ty+j.y}) rotate(${j.r}) scale(${j.sx},${j.sy})`);}};
  j.apply();return j;}
tl.to(j,{r:-62,duration:.42,onUpdate:j.apply},at);     // paksi putaran = titik asal tempatan
```

Peraturan terbitan: kumpulan **penempatan** (`translate`) dan kumpulan **yang
dianimasikan** sentiasa dua elemen berbeza. GSAP boleh terus menyentuh
`opacity`, `attr`, dan `x/y` pada elemen **tanpa** transform (rect/circle
dengan `x/cx`), atau `scaleX/scaleY` pada elemen tunggal (bbox-nya tetap).

## Hukum 6 — Sifar kapsyen, teks hanya diegetik

Projek rujukan tidak mempunyai satu pun ayat di skrin. Teks yang ada ialah sebahagian
dunia: papan "AIRLOCK", tangki "O2", plat "PUSAT DATA", papan "DIJUAL". Ayat
VO tidak ditulis semula di skrin — jika penonton perlu membaca, gambarnya yang
belum menerangkan. Ayat sorotan + pill highlighter milik mod kolaj, bukan
mod ini.

## Hukum 7 — Palet cerah flat; bukan kertas, bukan grain

Kertas krim + grain + kesan air ialah kulit *kartun kolaj* — dalam mod ini
kelihatan vintaj dan salah. Yang terbukti: langit gradien pucat
(`#BFDDE3 → #F6EFDD` atau `#EDB095 → #F8D8AD`), tanah `#D88560`/`#E6D5AC`, krim
`#FFF3DC`, navy `#345867`, teal `#237C80`, mint `#8DD3C3`, emas `#F4BC52`, koral
`#E0714F`. Flat fill, tanpa outline, tanpa tekstur, tanpa vignette. Bayang hanya
elips sentuhan di tanah dan sisi gelap bangunan 0,86–0,9× warna asas. Memilih palet
daripada tema tetap terpakai (Hukum #3 SKILL.md) — yang dikunci di sini hanya
**tanpa tekstur**.

## Watak: kepala raster + badan vektor

Saluran paip yang terbukti (identiti boleh daripada foto pengguna, boleh tanpa nama):

1. **Generate hanya KEPALA** (satu gambar, latar lut sinar). Prompt yang
   menjadi (tanpa menyebut jenama apa pun):
   > ONE isolated front-facing cartoon HEAD, centered, generous margin. No body,
   > no neck below the jaw, no shoulders, no text. VERY MINIMAL flat 2D
   > educational-cartoon style: broad softly rounded head, simple small ears,
   > hair as ONE solid silhouette (no strands, no highlights), eyes ONLY TWO
   > SMALL SOLID BLACK DOTS (no sclera, iris, highlights, eyelids), two tiny
   > eyebrow strokes, nose omitted, mouth a tiny curved smile line. Flat fills,
   > ~3 colors, no gradients, no outlines, no shading. A clean silhouette for a
   > cutout animation puppet.
   Tambah ciri identiti (warna kulit, gaya rambut, cermin mata, tudung biasa
   satu warna) sebagai ayat berasingan.
2. **Ekspresi & kerdipan dibuat setempat** — `scripts/kepala-ekspresi.py`: kesan dua
   anak mata (komponen gelap hampir segi empat sama di tengah muka) dan mulut (komponen
   lebar-nipis di bawahnya), lalu lukis semula: kerdipan = elips kulit + garis
   melengkung; cemas = mulut cekung; terkejut = bulatan. Menghasilkan
   `<nama>-{senang,cemas,kaget}[-kedip].png` + `kepala-meta.json` (bbox, anak mata,
   warna kulit). Tiada generate semula untuk ekspresi.
3. **Badan dilukis vektor** dengan hierarki Hukum 4; kepala dilekatkan pada sendi
   leher dengan `<image>` yang dagunya (bawah bbox) tepat pada (0,0) dan overlap
   14 px ke leher. Lebar kepala ≈ 150 px pada badan selebar 130 px.
4. Semua variasi kostum (baju, seluar, gaun) melalui warna & path badan; kepala
   yang sama digunakan semula. Master yang diluluskan dibekukan.

Tanpa akses generate: `character()` dalam starter mempunyai kepala vektor ringkas
(bulatan kulit, siluet rambut, dua titik mata, garis mulut) — cukup untuk
gaya ini.

## Pentas yang terbukti untuk cerita "proses & kesan"

Halaman rumah (watak + telefon, belon respons, isyarat terbang) · eksterior mesin
besar (push-in → dinding terangkat → isi menyala → tilt ke bumbung) · kilang tepi
sungai (dua arah aliran + anak panah bulat) · menara & langit (pentas tinggi:
tilt mengikut wap ke awan, hujan, angin) · perigi & keratan rentas tanah (permukaan
pada y≈520, lapisan bertimbun, akuifer, paip penyedut berlabel) · tanah kering &
kemarau (matahari naik, rekahan, tumbuhan layu, watak mengipas) · peta petak bendang
(grid terisi air berturutan, jalur hujan beranjak) · kembali ke pentas
sebelumnya dengan kamera lebih dekat sebagai penutup.

Skala tinggi watak ≈ 520 px pada skala 1 (kepala 186 + badan). Pentas
dengan bawah tanah: tinggi watak 0,85 dan lapisan ≤ 440 px supaya kepala dan
akuifer muat satu frame pada zoom 1,08.

## Pengesahan

Potret 20–24 saat kunci (`scripts/snap.mjs`) → contact sheet 4 lajur, lalu
nilai dengan mata: **ada frame yang wide?** kepala/menara terpotong? watak
"tercabut" pada sendi? benda yang sepatutnya muncul tiada (tanda tween menimpa
translate)? Untuk jujukan berterusan, render GIF 8 fps satu pentas penuh —
bukan montaj — untuk membuktikan tiada patahan. Selain itu semak mekanikal:
`grep` tiada `transformOrigin:'0px 0px'` / `rotation:` pada sendi, dan tiada
`tl.to(<kumpulan ber-translate>,{x|y})`.
