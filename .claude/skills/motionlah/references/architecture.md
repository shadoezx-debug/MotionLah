# Seni bina — struktur projek dan sebab di sebaliknya

Setiap keputusan di sini pernah salah dahulu sebelum betul. Bahagian "kenapa"
lebih penting daripada kodnya.

## Struktur fail

```
projek/
├── index.html          markup semua babak + penapis SVG motion blur
├── css/app.css         token warna, layout babak, state awal tersembunyi
├── js/three-scene.js   dunia WebGL ber-state (latar, zarah, ornamen, bloom)
├── js/timeline.js      SATU-SATUNYA tempat masa ditulis (GSAP master timeline)
├── js/util.js          splitChars + blurTween (motion blur berarah)
├── js/main.js          pelekat: fit stage, loop render, panel kawalan
└── tools/
    ├── serve.py        pelayan dev Cache-Control: no-store
    └── export-frames.mjs  render frame demi frame (puppeteer)
```

Boleh dipadatkan jadi satu fail (lihat `assets/starter-opener.html`) untuk
prototaip; pecahkan kepada struktur di atas sebaik sahaja babak > 3.

## Stage: 1920×1080 dikunci, kemudian di-scale

```css
#stage{position:fixed;left:50%;top:50%;width:1920px;height:1080px;
  transform:translate(-50%,-50%) scale(var(--fit));overflow:hidden}
```
```js
const s = Math.min(innerWidth/1920, innerHeight/1080);
```

**Kenapa:** komposisi tidak boleh berubah kerana saiz tetingkap. Posisi yang
diluluskan pada monitor 27" mesti sama semasa dirakam. Saiz tetingkap hanya
mengubah zoom, bukan layout.

## Rig kamera `#world`

```
#stage
└── #world            ← rig kamera: DI-SCALE/TRANSLATE oleh timeline
    ├── <canvas>      ← WebGL (latar 3D)
    ├── .bgfx         ← gradient overlay (blend screen)
    └── #dom          ← semua babak teks/UI
├── .leak             ← light leak: DI LUAR world, lapisan paling atas
├── .vignette, .grain
```

**Kenapa world membungkus canvas juga:** apabila kamera zoom, yang ikut
membesar mesti teks DAN latarnya.
Zoom pada layer teks sahaja terasa palsu; zoom seluruh dunia terasa seperti kamera.
Light leak pula MESTI di luar world: ia cahaya di hadapan lensa, bukan
sebahagian daripada dunia.

## State-driven WebGL

Scene Three.js langsung tidak tahu apa-apa tentang masa. Ia mendedahkan satu objek:

```js
const state = {
  grid: 0, dust: .5, nebula: .6, stars: 0, tunnel: 0, flow: 0,
  camX: 0, camY: 0, camZ: 16, camRoll: 0, bloom: .85, shake: 0,
  heroO: 0, heroS: 1, heroX: 0, heroY: 0, heroZ: 6,   // ornamen utama
};
```

dan timeline GSAP men-tween nombor-nombor itu. Fungsi `render(t)` menerima
`t = tl.time()`.

**Kenapa:** satu sumber kebenaran untuk masa. Scrub, pause dan export
automatik betul kerana WebGL tidak mempunyai jam sendiri.

**Peraturan `flow`:** benda yang "mengalir" (tunnel, hujan zarah) disimpan
sebagai JARAK yang di-tween (`flow: '+=300'`), posisi setiap zarah =
`(seed + flow*speed) % span`. JANGAN `pos += speed*dt` — itu pengumpulan
yang menjadikan scrub dan export tidak reproducible.

## Timeline: saat mutlak

```js
tl.fromTo(chars, {...}, {...}, 8.10);   // ← nombor mutlak, bukan "+=0.3"
```

**Kenapa:** rundown babak mengandungi nombor saat; menulis nombor yang sama
dalam kod menjadikan urutan terbaca sekali pandang, dan menganjak satu babak
tidak merebak ke babak lain. Sediakan pemalar `DURATION` di satu tempat.

## State awal dalam CSS, bukan dalam GSAP

```css
.hero, .line, .obj, .ornament { opacity: 0 }
```
```js
tl.fromTo(el, {opacity:0,y:60}, {opacity:1,y:0, immediateRender:false}, 8.1);
```

**Kenapa:** dengan `immediateRender:false`, CSS yang memegang keadaan
sebelum tween bermula — tanpanya semua elemen berkelip pada frame pertama.

**PERANGKAP yang pernah berlaku:** selector state awal kalah dari segi
specificity. `.card.ghost{opacity:.85}` mengalahkan `.card{opacity:0}` sehingga elemen
muncul mendahului animasinya. Jangan sekali-kali menulis `opacity` pada selector
yang lebih spesifik daripada selector state-awal; biarkan GSAP yang memberi
nilai akhirnya.

## Determinisme — senarai larangan

| Larangan | Gantinya |
|---|---|
| `Math.random()` dalam render loop | sinus frekuensi tinggi: `Math.sin(t*137.2)` |
| `Date.now()` / `performance.now()` | `tl.time()` dihantar sebagai parameter |
| `setInterval` untuk teks bergerak/menaip | tween `{i:0→n}` + `onUpdate` slice |
| pengumpulan `pos += v*dt` | posisi = fungsi(seed, state.flow) |
| `Math.random()` semasa SETUP dibenarkan | seed dibuat sekali semasa load, bukan setiap frame |

## Pelayan dev wajib no-cache

`python -m http.server` membiarkan pelayar menyimpan module JS lama melalui
heuristic caching — suntingan "tak berkesan", dan anda akan mengejar hantu.
Sentiasa guna pelayan yang menghantar `Cache-Control: no-store`
(`scripts/serve.py`). ES module tidak berjalan melalui `file://`, jadi pelayan
memang wajib.

## Pengesahan vs export — dua perkara berbeza

- **Pengesahan** (setiap kelompok perubahan): `scripts/snap.mjs` mengambil
  6–20 saat kunci melalui `OPENER.seek(t)`; hasilnya dilihat, bukan
  disimpan. Tanpa Node: `?debug=1` + screenshot manual.
- **Export** (hanya apabila pengguna minta MP4): render semua frame. Jangan
  tertukar — render penuh untuk "menguji" membazirkan ribuan imej dan tidak
  memberi sebarang penilaian.

## Export kepada video

Jangan rakam skrin untuk hasil akhir (frame drop). Memandangkan semuanya
deterministik: set `tl.time(frame/fps)` → tunggu 2× rAF (satu untuk GSAP
menulis style, satu untuk render loop melukis) → screenshot → ulang.
`scripts/export-frames.mjs` melakukannya melalui puppeteer; gabungkan dengan:

```
ffmpeg -framerate 60 -i frames/f%05d.png -c:v libx264 -pix_fmt yuv420p -crf 16 out.mp4
```

Dedahkan `window.OPENER = { tl, DURATION }` supaya skrip export (dan debugging
konsol) boleh mengawal timeline.

## Panel kawalan developer — tersembunyi

Jangan paparkan player dalam deliverable. Default: autoplay apabila dibuka, loop
apabila tamat, R ulang, Space jeda. Panel (play/pause, slider scrub, jam
`t.toFixed(2)`) hanya muncul dengan `?debug=1`; `?clean=1` = tanpa panel dan
tanpa autoplay untuk skrip export. Scrub masih alat semakan utama pengguna —
mereka berfikir dalam "saat ke-X" — tetapi melalui URL debug, bukan pada hasil.

## Pengesahan visual (bukan pilihan)

Selepas setiap kelompok perubahan: buka dalam pelayar, `tl.pause(); tl.time(X)` dalam
konsol untuk setiap saat kunci, screenshot, nilai dengan heuristik dalam
`anti-ppt.md`. Kod yang berjalan ≠ babak yang betul; hampir semua revisi
pengguna datang daripada MELIHAT, bukan daripada error.


## Bentuk deliverable: satu fail, tanpa pelayan

Semasa pembangunan boleh multi-file (css/, js/) + pelayan no-cache. Tetapi yang
DISERAHKAN ialah satu `index.html` yang boleh diklik dua kali:

- `<style>` dan `<script type="module">` ditulis inline. Sebabnya teknikal:
  Chrome menolak `<script type="module" src="js/app.js">` daripada `file://`
  (origin `null` → CORS), manakala module inline boleh `import` daripada
  CDN https tanpa masalah.
- Import map + GSAP/Three daripada CDN masih digunakan (perlu internet, tidak
  perlu pelayan). Font Google juga.
- Aset tempatan (ikon, imej) cukup dengan path relatif — `<img src="icon.png">`
  selamat pada `file://`.
- Elakkan `fetch()`/XHR ke fail tempatan — itu disekat pada `file://`.
- Node/puppeteer hanya untuk render MP4; jangan sampai pengguna menyangka opener
  memerlukan `node_modules`. Terangkan itu dalam README. Tanpa Node: rakam skrin
  (dengan catatan boleh berlaku frame drop). Tanpa Python: tiada apa yang hilang —
  pelayan hanya perlu jika memakai module tempatan, dan deliverable satu-fail
  tidak memakainya.
- Skrip render/snap menggunakan default `pathToFileURL(process.cwd())` supaya
  berfungsi tanpa pelayan; URL http masih boleh dihantar melalui env `URL`.

Proses inline yang selamat: baca css & js, gantikan tag `<link>`/`<script src>`
dengan kandungannya, pastikan JS tidak mengandungi `</script>`, kemudian padam folder
sumbernya supaya tiada dua kebenaran.
