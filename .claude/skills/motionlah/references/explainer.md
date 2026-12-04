# Explainer — cerita bergambar, bukan promo

Untuk kartun pendidikan flat berwatak (gaya 6, **kartun pentas**: satu pentas
per babak, rig sendi, sifar kapsyen), baca [kartun-panggung.md](kartun-panggung.md).
Bilangan ayat tidak menentukan bilangan shot; lebih banyak gerakan kamera juga
bukan automatik lebih menarik. Bahagian resipi kolaj di bawah ialah pilihan, bukan
corak wajib untuk semua explainer.

Dua gaya explainer yang paling kerap digunakan:

| | Kartun + VO | Jurnalisme visual (foto) |
|---|---|---|
| Sesuai untuk | sains/pendidikan, ±75 saat, 9:16 | berita/geopolitik, ±75 saat, 9:16 |
| Latar | kertas krim bertekstur + kesan warna | hitam pekat + grain nipis |
| Gambar | ilustrasi flat di-generate (GPT Image 2) lalu latar dibuang → cutout | foto asli berlesen bebas (Wikimedia Commons, NASA, DVIDS) |
| Teks | Bricolage Grotesque tebal + Caveat (tulisan tangan) | Barlow Condensed tebal + IBM Plex Mono (kicker) |
| Aksen | pill warna (oren/teal/merah/mustard), conteng marker | highlighter kuning, merah untuk amaran, garis putus-putus |
| Suara | VO diikat ke timeline | tanpa VO — teks membawa cerita, beat 3–5 saat untuk dibaca |

Opener menjual satu perasaan; explainer **menghantar satu hujah**. Hukum
anti-PPT tetap terpakai, tetapi dengan dua kelonggaran: satu babak boleh ada
ayat + satu angka/anotasi, dan mockup/peta/graf boleh "padat" kerana
dibaca sebagai gambar.

## Langkah sifar: pastikan gaya, nisbah, tempoh, suara

Pengguna selalunya hanya kata "buatkan explainer tentang X". Jika dibiarkan,
model mereka gaya, nisbah, DAN tempoh — boleh jadi 10 minit. Sebelum
menulis apa-apa, ajukan SATU soalan (guna mekanisme soal-jawab ejen anda
jika ada; jika tiada, tulis senarainya dan tunggu jawapan) yang mengandungi empat perkara.
Langkau bahagian yang sudah disebut pengguna; jika ada video rujukan, gaya
diambil daripadanya (iramanya — lihat SKILL.md Hukum #3).

**Gaya** (sertakan satu baris cadangan: sejarah → 4 atau 1; berita → 2;
produk → 3; gerakan/laluan → 5; sains/pendidikan berwatak → 6; topik ringan → 1;
pendidikan umum → kartun kolaj `starter-explainer-kartun.html` ialah cadangan pertama):

| # | Gaya | Rasanya | Sesuai untuk | Aset |
|---|---|---|---|---|
| 1 | Kartun kolaj | kertas krim, cutout ilustrasi flat, pill warna, tulisan tangan | pendidikan sains/kanak-kanak, topik ringan | ilustrasi di-generate → latar dibuang |
| 2 | Jurnalisme visual | hitam, foto asli, highlighter kuning, tag sumber | berita, isu tular, geopolitik | foto berlesen bebas (Wikimedia/NASA) |
| 3 | Katalog putih | putih berpetak grid, cutout foto, tipografi campur, conteng | produk, jenama, profil syarikat | foto produk/orang, latar dibuang |
| 4 | Lakaran vintaj | kertas sepia, ukiran/etsa, serif klasik, anotasi karat | sejarah, biografi, penemuan | ilustrasi gaya ukiran di-generate |
| 5 | Aksi berterusan (vektor) | dunia mengalir, satu subjek, angka di dalam dunia, tukar sudut | kelajuan, laluan, pengangkutan, sukan, proses | 100 % SVG dilukis, tanpa generate |
| 6 | Kartun pentas | flat cerah, satu pentas per babak, watak bersendi beraksi, mesin/air/tumbuhan hidup, tanpa kapsyen | pendidikan sains/sosial berwatak, proses & kesan, cerita | badan & dunia vektor; kepala di-generate → ekspresi setempat |

**Tiga perkara lain dalam soalan yang sama:**

| Perkara | Pilihan | Default jika "terpulang" |
|---|---|---|
| Nisbah | 16:9 (YouTube/skrin) · 9:16 (Reels/TikTok/Shorts) · 1:1 | 16:9 |
| Tempoh | 30 saat · 60 saat · 90 saat | 60 saat |
| Suara | VO + kesan bunyi ElevenLabs (dibuat sebelum animasi) · kesan bunyi sahaja · VO dirakam pengguna kemudian (bina dulu, retime kemudian) · tanpa suara | plugin ElevenLabs disambungkan → VO + kesan bunyi; tidak disambungkan → tanpa suara, skrip VO tetap ditulis |

Yang TIDAK ditanya: kapsyen (default tiada) dan pemain/player (default tiada,
autoplay + loop).

**Pagar tempoh:** ikut tempoh brief dan VO; default tetap ringkas. Bilangan
babak ditentukan oleh konteks yang berubah. Beberapa ayat boleh menggunakan
satu dunia dengan aktiviti yang berkembang. Bahan berlebihan dipotong,
bukan videonya dipanjangkan. Permintaan "10 minit" → sahkan, kemudian pecahkan
per bab ≤ 90 saat dengan fail berasingan.

## Penyerahan: suara dahulu jika ElevenLabs disambungkan, skrip dalam mesej jika tidak

**Plugin ElevenLabs disambungkan (laluan utama):** skrip diluluskan →
VO per babak + kesan bunyi di-generate → tempoh diukur → animasi dibina mengikut
tempoh itu → `AUDIO_PLAN` diisi → render MP4 bersuara. Semua langkah ada dalam
`references/suara-elevenlabs.md`. Mesej penutup tetap mengandungi skrip VO ringkas supaya
pengguna tahu apa yang diucapkan pada setiap babak.

**Tanpa ElevenLabs / pengguna merakam sendiri:** urutan bakunya: bina tanpa
suara dengan timing bacaan → serahkan `index.html` + skrip VO DI DALAM mesej
penutup → minta pengguna merakam/generate dan menghantar semula audionya → retime
video mengikut audio itu. Contoh penutup:

> Skrip VO (satu perenggan = satu babak, angka ditulis dengan perkataan):
> 1. …
> 2. …
> Rakam atau generate dengan suara pilihan anda — bercakap wajar, jeda ±1 saat
> antara perenggan, format wav/mp3 bebas — lalu hantar ke sini; video akan
> saya segerakkan dengan suara itu.

Skrip yang sama disimpan sebagai `vo-script.md`. Jangan hanya menulis
"skrip ada dalam fail": pengguna membaca mesej, bukan folder.

## Mulakan dengan starter yang betul

Explainer SENTIASA bermula daripada starter gayanya (folder `assets/`):
`starter-explainer-kartun.html`, `starter-explainer-jurnalisme.html`,
`starter-explainer-katalog.html`, `starter-explainer-sketsa.html`, atau
`starter-explainer.html` untuk aksi berterusan. Kelimanya satu rig; yang berbeza
hanya PERMUKAAN (tekstur latar, jenis aset, fon, warna). Dua mod gerakan:

| Mod | Dunia | Gerakan utama | Gaya yang menggunakannya |
|---|---|---|---|
| ALIRAN | strip parallax mengalir daripada profil kelajuan, subjek diam dalam frame, objek dunia melintas | dunia bergerak | aksi berterusan (vektor) |
| KOLAJ | kertas/foto/putih diam berisi cutout & foto, boleh lebih besar daripada frame | kamera: `into` → `settle` → `look` → `home` lalu DIAM; aset `fly` dan tetap bergoyang | kartun kolaj, jurnalisme foto, katalog putih, lakaran vintaj |

Kedua-duanya boleh dicampur dalam satu video (cth. kolaj untuk sejarah, lalu
whip ke peta simulasi). Starter kolaj sudah mengandungi contoh koreografi wajib:
mulakan close-up aset A → `look` ke aset B → `home` (zoom out selesai) → barulah
`say` ayat + `draw` anotasi + label → `unsay` → `into`/`settle`
push-through ke babak 2 yang terletak di luar frame (bukan seksyen
yang di-fade).

Perangkap scrub: `tl.pause(t)` GSAP menekan callback (`suppressEvents`), jadi
`onUpdate: applyCam` tidak berjalan semasa snapshot/scrub walaupun semasa dimainkan
biasa berjalan. `seek` mesti `tl.pause(t,false)` lalu `applyCam()`. Yang tidak boleh: menulis dari kosong atau daripada starter
opener — hampir pasti berakhir dengan "seksyen yang di-fade".

## Default yang sering disangka salah

- **Nisbah: default 16:9 (1920×1080) atau ikut skrin pengguna.** 9:16 HANYA
  jika pengguna memintanya (Reels/TikTok/Shorts). Jangan andaikan explainer =
  menegak.
- **Tanpa player.** Autoplay + loop; panel scrub hanya `?debug=1`.
- **Tanpa sarikata/kapsyen.** Default tiada teks pendamping VO di bawah
  skrin; kapsyen hanya jika pengguna minta. Maklumat dibawa oleh angka besar,
  label yang hidup dalam dunia (papan nama, tanda stesen), dan gambar.
- **Pelajari prinsip rujukan, jangan salin perkakas susun atur.** Panel
  tiga lajur, sarikata bawah, bentuk odometer — jika rujukan menggunakannya,
  itu contoh, bukan resipi. Ambil prinsipnya (angka dalam dunia, subjek terus
  bergerak) lalu zahirkan dengan cara sendiri.
- **Pentas diskalakan ke tetingkap dengan `position:absolute; left:50%;
  top:50%; transform:translate(-50%,-50%) scale(s)`**, bukan grid
  `place-items:center` — sel grid mengikut ketinggian pentas mentah, lalu
  pentas tertolak ke bawah dan terpotong.

## Struktur yang dipelajari daripada rujukan (bukan ditiru)

Explainer kolaj dan explainer jurnalisme visual yang baik mempunyai rangka
yang sama, dan rangka inilah yang boleh digunakan semula:

1. **Hook** = satu gambar + satu dakwaan yang menimbulkan rasa ingin tahu (tular, angka
   pelik, soalan).
2. **Soalan eksplisit** di skrin ("Kenapa boleh jadi begini?", "Kenapa tahun ini?").
3. **Konteks visual**: peta / foto lokasi / ilustrasi dunia, dengan label
   dan satu bulatan merah pada titik penting.
4. **Angka besar** yang mengira naik, lalu dibandingkan (bar sebelum/selepas).
5. **Garis masa** 2–3 tarikh, satu ayat per tarikh.
6. **Graf** yang melukis diri (garis harga, kawasan di bawahnya).
7. **Kesan kepada penonton** ("terasa di dompet setiap hari").
8. **Penutup yang bergema ke hook** + senarai sumber kecil.

Jangan ambil: palet, fon, susun atur persis, maskot, ayat. Gantikan semuanya.

## Satu babak = 3–5 elemen yang bertindan (bukan satu gambar)

Kegagalan yang lazim: setiap babak hanya SATU cutout + satu ayat. Walaupun kamera
sudah bergerak, penonton tidak tahu "bagaimana rupanya" hal yang diceritakan — satu
simbol tidak cukup untuk menerangkan. Explainer kewartawanan yang baik (±20 beat per
30 saat) menggunakan corak berikut:

1. **Akresi per frasa.** Setiap frasa VO MENAMBAH satu elemen; elemen lama
   kekal di tempatnya. Babak selesai dengan 3–5 elemen (maksimum 5) yang
   bersama-sama menerangkan: subjek (foto/cutout) + bukti (dokumen, keratan,
   skrin) + skala (angka atau grid pengulangan) + label/cap tarikh +
   conteng. Contoh "mesej musuh tidak dapat dibaca" = kapal → kapal selam melintas →
   radio pemintas → helaian telegram berisi sandi yang terus berubah + cap
   RAHSIA → ayat.
2. **Bukti, bukan hiasan.** Pilih elemen yang menjawab "bagaimana
   bentuknya?": dokumen taip dengan cap (nama kes · BERSALAH),
   keratan akhbar dengan frasa disorot, kad sumber (lencana media + tajuk),
   skrin/mockup, blok tarikh. Dokumen dibina dalam HTML (kertas putih +
   border nipis + mono + cap condong merah) — tidak perlu di-generate.
3. **Pengulangan untuk skala.** Satu gambar digandakan jadi grid (foto murid sekolah
   jadi berpuluh-puluh; satu rotor mesin jadi 12 rotor)
   dengan stagger `back.out` — lebih terasa daripada angka sahaja. Angka
   tetap ada, tetapi bukan satu-satunya.
4. **Foto → dokumen.** Foto zoom out lalu rupa-rupanya ada pada kulit majalah /
   akhbar; blok tahun muncul di sebelahnya. Satu aset, dua makna.
5. **Elemen yang bergerak sendiri** (deterministik daripada `tl.time()`):
   huruf sandi bertukar lalu terurai jadi teks boleh dibaca, jarum jam berlari ke
   tengah malam, angka mengira naik, tukul hakim diketuk.
6. **Kamera tetap satu per babak**: elemen bertindan pada kawasan yang sama;
   kamera `look` sedikit (±200 px, z 1–1,15) untuk menyambut elemen baharu.
   Elemen baharu = look kecil, bukan cut.
7. **Had teks tidak berubah**: satu ayat besar + satu label per babak.
   Dokumen/cap/blok tarikh/nota tangan dikira OBJEK (dibaca sebagai
   gambar) bukan peringkat teks — syaratnya isi ≤ 3 baris pendek.
8. **Aset tambahan pantas**: prop fotoreal "studio product photo,
   isolated on pure white" (Higgsfield `gpt_image_2_5`, tanpa muka orang
   sebenar) ditindan `mix-blend-mode:multiply` — latar putihnya lenyap di atas
   grid tanpa buang latar. Jangan beri `drop-shadow` pada elemen multiply
   (bayangannya jadi segi empat); bayangan sudah ada dalam fotonya. Foto arkib
   berlatar rumit tetap melalui `image_background_remover` (perlukan `prompt`),
   lalu pangkas margin lut sinar (bbox alpha) supaya saiz CSS = isi.
9. Jika `remove_background` membuang subjeknya (kapal hilang, tinggal haluan
   kapal lain), jangan dipaksa — generate prop pengganti.

Helper dalam `assets/starter-explainer-katalog.html`: `slam` (cap
dihentak), `block` (blok tarikh disingkap dari kiri), `multiply` (grid
berturutan); CSS `.doc`, `.stampblk`, `.pnote`, `.grid`, `.cut.card`.

## Resipi teknikal

**Pentas 9:16**: `#stage` 1080×1920, `fit()` sama seperti 16:9. Tajuk
88–168 px, kicker mono 26 px, kredit foto 20 px kiri-bawah.

**Ayat per perkataan** (`say/unsay`): setiap perkataan `<span class="wd">` (nowrap)
masuk `yPercent 60→0, scaleY 1.3→1`, stagger 0.07–0.12, blur menegak;
kata kunci `<span class="wd hl"><i></i>kata</span>` — `<i>` ialah
highlighter yang `scaleX 0→1` dari kiri SELEPAS perkataannya selesai
(`hlAt`). Frasa yang mesti boleh patah baris JANGAN dijadikan satu `.wd`
(itu punca teks melimpah ke luar frame pada 9:16).

**Foto** (`photo(sel, at, end, {from,to,x,y})`): `object-fit:cover`, masuk
dengan blur berarah, lalu Ken Burns `scale 1→1.12–1.25` + anjak sedikit
sepanjang babak (`ease:'none'`). Gradasi gelap di atas/bawah (`.dim`,
`.top`) supaya teks kontras. Grain ringan `mix-blend-mode:overlay`.

**Cutout ilustrasi** (`enter/leave`): masuk dari bawah dengan overshoot
`back.out(1.4)`, drop-shadow pada elemen pembungkus. Penapis warna (grayscale)
letak pada `<img>`, bukan pembungkus — `blurTween` menulis `filter` pada
pembungkus dan memadam penapis lain.

**Anotasi SVG** (`draw`): `strokeDasharray = L`, `strokeDashoffset L→0`.
Set `opacity:0` sehingga saat mulanya — linecap bulat pada panjang 0 kelihatan
sebagai titik sesat. Garis putus-putus tidak boleh guna dashoffset (akan
"berjalan"); guna `clip-path: inset()` yang dibuka dari kiri (`drawDash`).

**Peta**: imej satelit domain awam (NASA MODIS/Worldview) sebagai dasar +
label `.tag` mono dengan garis kiri kuning + bulatan merah + garis putus-putus
laluan. Lebih jujur dan lebih pantas daripada melukis peta sendiri.

**Graf garis**: kira titik daripada data dalam JS, `path` dilukis dengan
dashoffset, kawasan gradasi fade-in selepasnya, titik data pop stagger, label
hanya untuk 2–3 titik penting (awal, puncak, akhir).

**Angka besar**: tween objek `{v}` → `textContent = Math.round(v)`;
`font-variant-numeric: tabular-nums`.

**Tint per babak**: lapisan `.tint` penuh frame (malam/sejuk/gelap) di
dalam `#world`, di-tween opacity — murah dan terus mengubah mood.

**Potongan antara babak** (`cut`): tolak dunia 1.05× lalu babak baharu
lahir 1.08–1.12× dan memendap ke 1 dalam 0.8 saat; elemen lama keluar ke
atas dengan blur SEMENTARA yang baharu masuk. Kamera tetap bernafas di antaranya.

**Retime ke VO yang datang kemudian** (video direka dahulu tanpa suara).
Tanpa ffmpeg: buka `scripts/vo-pauses.html`, pilih audionya, salin `SEG`
(mula setiap potongan ucapan), `PARA` (mula setiap perenggan = babak) dan
`DUR`; angkanya sama dengan `silencedetect` (ambang -30 dB relatif
puncak, jeda >= 0,45 saat, perenggan >= 0,8 saat; ubah jika VO bising).
Langkahnya:
jangan tulis semula build(). Bungkus `tl.to/fromTo/set` dengan pemetaan
kedudukan linear per babak `T(t)` daripada sempadan babak lama (OLD) ke permulaan
perenggan VO (NEW, daripada silencedetect jeda ≥0,9 saat; VO bernoise perlukan
ambang −25 dB). Tempoh tween kekal; hanya kedudukannya yang meregang. Peralihan
push-through dikira terus pada masa baharu (`T(cut)-.9`) supaya tetap
tepat. Satu fail VO lebih mudah daripada lapan klip.

**VO diikat timeline** (jika ada): semua starter sudah ada blok
bertanda "SUARA …" — cukup isi `window.AUDIO_PLAN` (`vo` per klip, `sfx`,
`music`); main balik, scrub, loop, dan penahanan autoplay sudah dikendalikan, dan
`scripts/render_mp4.py` membaca pelan yang sama untuk mix MP4. Tempoh babak mengikut
tempoh klip (ukur dahulu dengan ffprobe atau `vo-pauses.html`). Satu fail VO panjang
tetap boleh melalui `<audio id="vo">` + retime.

## Sumber gambar

- **Di-generate** (kartun): Higgsfield `gpt_image_2` (1k, medium), prompt
  satu gaya untuk semua aset ("flat vector, outline coklat tebal, warna
  hangat, latar putih polos"), lalu `remove_background` → PNG lut sinar.
  Generate dalam satu batch supaya gayanya seragam.
- **Foto asli** (kewartawanan): Wikimedia Commons API
  `action=query&generator=search&gsrnamespace=6&prop=imageinfo&iiprop=url|extmetadata&iiurlwidth=1920`
  → semak `LicenseShortName` (Public domain / CC BY / CC BY-SA), muat turun thumb
  1920 px, tulis kredit di skrin. NASA (MODIS/Worldview) dan DVIDS/DoD
  domain awam. Jangan guna tangkapan skrin berita/TV.
- Jika foto lokasi yang tepat tiada, guna foto sejenis dan beri label
  "ilustrasi" — jangan berpura-pura.
- **Video pelengkap**: klip 3–8 saat sebagai lapisan footage (`techniques.md` §9b) — daripada pengguna,
  stok berlesen, atau generate melalui MCP jika diluluskan (label "ilustrasi/rekonstruksi" pada
  topik fakta). Klip tetap dibungkus reka bentuk babak: kad, bingkai, anotasi, angka.

## Entiti yang disebut WAJIB tampil (peraturan krusial)

Kegagalan yang lazim: nama syarikat disebut tanpa foto syarikatnya, nama
penemu disebut tanpa wajahnya, "17 kilang" tanpa kilangnya, produk disebut
tanpa pembungkusnya — penonton tidak dapat mengaitkan perkataan dengan gambar. Prosedur:

1. Daripada skrip, tulis **senarai entiti**: orang, syarikat, bangunan/bandar,
   produk/varian, peristiwa. Setiap entiti = satu gambar pada babaknya.
2. Urutan sumber: foto bebas lesen (Commons/NASA) → foto rasmi daripada laman
   produk/artikel (`og:image` halaman, kredit dicatat) → foto kiriman
   pengguna → generate fotoreal berlabel "ilustrasi" hanya untuk tempat/objek
   generik (kilang, barisan pengeluaran), **tidak pernah** untuk wajah orang sebenar.
3. Foto orang daripada komposit/meme (cth. tangkapan skrin tular) boleh dipotong
   dan dibuang latarnya jadi cutout — hasilnya malah sesuai dengan gaya
   kolaj. Catatkan sumbernya.
4. Jika semuanya gagal, tanya pengguna sebelum menggunakan siluet/placeholder.

## Kebolehbacaan di telefon (peraturan keras)

Keterangan ilustrasi 22 px dan sub-label nama 26 px hampir tidak boleh dibaca,
apatah lagi di telefon. Video 9:16 ditonton pada skrin ±6 inci,
dan safe-area scale 0,78 mengecilkan semuanya lagi. Saiz MINIMUM pada
pentas 1080 px (sebelum safe-scale):

| jenis teks | minimum |
|---|---|
| body copy / keterangan | 44 px |
| label nama, kicker, tahun | 34 px (sub-label 32 px) |
| kredit / sumber | 30 px, kontras cukup (opacity ≥ .6) |
| anotasi tulisan tangan | 48 px |
| tajuk | 100 px ke atas |

Jika menggunakan safe-scale, darabkan 1/0,78 dahulu. Tiada teks di bawah
30 px, noktah. Jika ada maklumat yang "tidak muat", pecahkan ke babak lain
atau buang — bukan dikecilkan.

## Variasi, bukan corak tetap

Dua tabiat yang membuat video terasa "itu-itu sahaja":

- **Teks hantu / angka tahun besar**: pilih SATU gaya untuk satu video
  (outline pada satu babak dan isi pada babak lain terasa tidak
  konsisten) — dan pastikan kelihatan: isi lut sinar ≥ .18–.25, jangan
  .08–.12 kerana bersatu dengan latar. Gaya lain (outline, blur, terpotong
  tepi) digunakan dalam video lain, bukan dicampur dalam satu video.
- **Bulatan / anotasi** tidak semestinya putus-putus. Bergilir:
  garis penuh nipis, garis warna aksen, garis berganda, kotak bucu, garis bawah tangan,
  atau tanpa bulatan langsung.

## Aset mesti terasa hidup

Ayunan cutout ±10 px selama 2 saat kelihatan statik. Minimum:
ayunan ±22–28 px dengan tempoh 1,3–1,8 saat (`sine.inOut`, yoyo), ditambah
putaran kecil ±1,5° dan pertumbuhan skala 1→1,06 perlahan sepanjang babak,
serta anjak x beberapa belas px. Beri fasa/tempoh berbeza per objek supaya
tidak serentak. Untuk objek besar (kapal, bandar) tambah gerakan
arah (belayar, tolak kamera) dengan `ease:'none'`.

## Kamera explainer: resipi kolaj close-up → meluncur → zoom out

Prinsip umum saiz shot untuk semua jenis video ada dalam `techniques.md` §3b.
Ini satu resipi untuk kolaj berteks. Untuk animasi watak/proses, kamera boleh
menetap, mengikut subjek, atau menyusuri sistem selepas reveal awal. Jangan
memaksakan resipi ini pada setiap segmen; gunakan keperluan naratif sebagai sebab.

Resipi ini menjawab tiga kegagalan lazim: (a) animasi yang hanya
"elemen masuk, elemen keluar" terasa PPT; (b) selepas kamera zoom out lalu
menolak lagi ke nota, "maklumat lain terpotong"; dan potongan terus daripada
lebar ke close-up "terkesan tiba-tiba kerana latar tiba-tiba zoom in".

- Rig `#world` = kamera: state `C={x,y,z}` (titik fokus dalam koordinat
  babak + zoom), dikenakan setiap frame: `transformOrigin:'0 0'; scale:z;
  x:540-sx*z; y:960-sy*z` dengan (sx,sy) titik fokus selepas safe-scale.
  Helper `look(at,x,y,z,dur,ease)`; `HOME` = kedudukan identiti (pusat frame,
  z 1) — kira daripada safe-scale, bukan sembarangan (540,960).
- **Corak per babak**: lahir pada close-up aset pertama (z ≈ 1,4, memendap
  ke 1,32) → meluncur ke aset kedua semasa ia masuk → zoom out ke HOME semasa
  tajuk muncul → **diam** pada HOME sehingga peralihan. Tiada tolakan lagi
  selepas zoom out; nota/laluan cukup dianimasikan elemennya.
- **Peralihan = push-through** (bukan jump): 0,9 saat sebelum cut, elemen lama
  sudah pergi dan kamera menolak (`power2.in`) ke titik aset pertama babak
  seterusnya; tepat pada cut babak baharu lahir pada framing itu dan kamera
  memendap (`power3.out`). Latar yang berterusan membuat potongan tidak terasa.
  Aset pertama mesti sudah masuk ≤ 0,1 saat selepas cut supaya close-up tidak
  kosong.
- **Urutan wajib: zoom out SELESAI dahulu, barulah teks muncul.** Sebabnya:
  teks yang lahir serentak (atau lebih awal) dengan zoom out "terasa
  terpotong". Tajuk, body, label tahun, nota tangan — semuanya
  dijadualkan ≥ 0,1 saat selepas `home()` selesai. Zoom out dibuat singkat
  (1,0–1,2 saat) supaya masih ada masa membaca; jika tidak muat, buang satu
  ayat (ayat pembuka yang sudah dibawa VO ialah calon pertama).
- Panorama (bandar, kapal): pan menyusur 2,5–3 saat pada z 1,3–1,5, barulah ke
  HOME. Objek yang masuk dari tepi "disambut" kamera yang turut bergerak.
- Wajib: latar/kertas jauh lebih luas daripada frame (`inset:-1400px`) dan
  vignette DI LUAR rig; jangan tindan tween scale lain pada rig (kamera
  bernafas digantikan koreografi ini).

## Format sosial (IG Reels / TikTok / Shorts)

- **Safe area**: bungkus semua babak dalam `.safe{transform:scale(.78);
  transform-origin:50% 45%}` → margin atas ±190 px, bawah ±230 px pada
  1080×1920 supaya tidak tertutup kapsyen/navigasi. Grid/latar tetap penuh.
- **Tanpa kawalan**: tiada overlay Play mahupun slider. R = replay,
  space = pause. `?clean=1` tetap ada untuk render.
- **Suara mesti kedengaran sejak awal.** Pelayar menyekat audio autoplay tanpa
  gerak isyarat (juga pada `file://`), dan pengguna menganggap "suara tidak keluar"
  sebagai pepijat. Dua lapis:
  1. Pada halaman: cuba `vo.play()`; jika berjaya → play dari 0 bersuara.
  2. Jika ditolak: **JANGAN mula tanpa suara** — tahan pada frame awal dengan
     petunjuk kecil "ketik / tekan mana-mana butang", lalu gerak isyarat pertama
     memulakan video + suara serentak dari 0. (Memainkan visual dahulu lalu
     restart apabila diketik terasa seperti suara hilang.)
  Jangan buat fail pelancar (`.cmd`, `.bat`, skrip shell) untuk memaksa
  autoplay — deliverable cukup `index.html` (+ `assets/`). Helah
  play-muted-lalu-unmute juga tidak berfungsi: unmute tanpa gerak isyarat tetap
  disekat.

## Fakta

Explainer berita wajib bersumber: cari dahulu (EIA/badan rasmi, media besar,
Wikipedia Current Events untuk tarikh), simpan senarai sumbernya dalam README
dan paparkan ringkasannya pada kad penutup. Angka yang tidak disahkan
tidak dipaparkan — tulis dakwaan kualitatifnya sahaja.

## Perangkap yang sudah berlaku

| Gejala | Punca | Penawar |
|---|---|---|
| Ayat melimpah ke luar frame 9:16 | satu frasa panjang dijadikan satu `.wd` nowrap | pecahkan per perkataan |
| Mockup telefon menutup baris ke-3 tajuk | kedudukan telefon dikira untuk tajuk 2 baris | ukur tinggi tajuk sebenar, telefon bermula ≥ 60 px di bawahnya |
| Cutout tetap berwarna walaupun diberi grayscale | `blurTween` menimpa `filter` pembungkus | penapis warna pada `<img>` |
| Titik merah sesat sebelum conteng dilukis | linecap bulat pada dash length 0 | `opacity:0` sehingga `draw` bermula |
| Latar kanvas WebGL tidak diperlukan | explainer 2D | langkau Three.js; cukup rig `#world` + tint + grain |


## Gaya ketiga: "katalog putih" (cutout foto pada latar putih)

Ciri gaya: latar putih berpetak grid nipis, cutout produk, objek terbang melepasi
kanta, bulatan putus-putus, tipografi script + sans tebal condong.
Sesuai untuk explainer produk atau jenama (±60 saat, 9:16, tanpa VO) dengan warna
dan foto asli — bukan hitam-putih, bukan kartun.

- Latar `#fff` + grid 120 px `rgba(0,0,0,.07)` yang dipudarkan ke tepi (mask
  radial). Tanpa grain, tanpa vignette — bersih.
- **Cutout** = foto Commons yang latarnya dibuang (import URL ke Higgsfield
  `media_import_url` → `remove_background`; lebih boleh dipercayai daripada upload +
  PUT). Bayangan dua lapis `drop-shadow` (jauh lembut + dekat nipis).
- **Prop sokongan** (penyepit, glob, blok mi) boleh di-generate fotoreal
  "studio product photo, isolated on pure white" lalu dibuang latarnya.
- **Tipografi campur** per beat: script (Caveat) untuk penghubung ("lihat
  bagaimana", "lalu…"), sans 900 untuk subjek, italic 900 untuk angka/dakwaan,
  kicker mono-ish huruf besar berjarak lebar, body copy kecil kelabu.
  Masuk: script `scale .7→1 back.out`, bold dari kiri dengan blur mendatar,
  body per baris.
- **Bulatan putus-putus** di sekeliling objek utama: `stroke-dasharray` tetap,
  dilukis dengan `clip-path: inset()` dari kiri (bukan dashoffset).
- **Objek melepasi kanta** (`pass`): cutout besar terbang melintang serong dengan blur
  mendatar malar, 1.2–1.3 saat, lalu hilang — digunakan 1–2× per babak.
- Peta dunia SVG opacity ~.16 + titik merah + garis putus-putus laluan.
- Perangkap: cutout tinggi (foto potret) mudah berlanggar dengan body copy — kira
  tinggi daripada nisbah foto; letak body copy DI ATAS peta/objek jika perlu.
- **Elemen bukti** (explainer tokoh sejarah ±50 saat, 9:16, VO): kad foto
  (`.cut.card`: foto arkib berbingkai putih 16 px, grayscale ringan),
  dokumen taip (`.doc`: tajuk Inter berjarak lebar + Plex Mono + cap
  `.stamp` merah/hijau yang dihentak `slam`), blok tarikh (`.stampblk`
  hitam/kuning disingkap `block`), nota tangan (`.pnote` Caveat pada
  kertas krim), grid pengulangan (`.grid` + `multiply`), jam SVG dengan
  jarum yang di-tween `rotation` + `svgOrigin`. Lihat bahagian "Satu babak =
  3–5 elemen".
- 9:16: W=1080, H=1920, bungkus `#world` dalam `.safe` (scale .78);
  kawasan babak 1080×1920 disusun dalam dunia (jarak 1600 px mendatar, 2400–3000
  px menurun supaya baki cutout babak sebelumnya tidak kelihatan), kertas
  grid dibuat 14000×12500 px supaya semua kawasan tertutup.


## Gaya keempat: "buku lakaran vintaj" (ukiran sepia pada kertas lama)

Digunakan untuk explainer sejarah (enjin stim, 64 saat, 9:16, tanpa suara).

- Semua gambar di-generate satu batch dengan awalan prompt yang sama:
  "Vintage 19th-century copperplate engraving illustration, fine sepia ink
  cross-hatching, etching style … isolated on a plain white background, no
  text, no border". Potret tokoh sejarah: "engraved portrait … bust inside an
  oval" — sebut era/profesion, bukan nama, lalu beri label nama di skrin dan
  kredit "ilustrasi gaya ukiran".
- Latar dibuang (remove background) lalu cutout dipasang dengan
  `mix-blend-mode:multiply` di atas tekstur kertas (juga di-generate, 9:16)
  supaya dakwat "meresap" ke kertas; bayangan hanya untuk objek besar.
- Tipografi: serif display tebal (Playfair Display 900) + italic Garamond
  untuk ayat penghubung + small-caps berjarak (Cinzel) untuk label tahun/
  nama; anotasi tulisan tangan warna karat; highlighter emas lut sinar.
- Tahun besar sebagai "ghost" outline di atas, label "Tempat · Tahun" di
  bawahnya — ini garis masa tanpa garis masa.
- Had kadar (rate limit) penjana (maks 4 job serentak): hantar remove-background
  secara berperingkat 3–4 sekali gus.


## Gaya kelima: aksi berterusan — satu subjek yang tidak pernah berhenti

Penawar untuk explainer yang "terasa seperti slide PPT" walaupun kameranya sudah
berkoreografi. Contoh coraknya: explainer sukan berkelajuan tinggi (ilustrasi
flat, 16:9): semua fakta disampaikan TANPA menghentikan aksinya. Boleh 100 %
vektor SVG yang dilukis secara prosedur dalam JS (tanpa gambar generate) — justeru
itu yang memberi rasa motion graphic After Effects.

Prinsip (urutan penting):

1. **Satu wira, dari saat 0 hingga akhir.** Subjek utama (atlet, kereta api,
   motosikal, kurier) tidak pernah keluar frame. Yang bertukar ialah DUNIA di
   sekelilingnya, bukan subjeknya. Jika ada 10 babak, wira hadir pada kesemua 10.
2. **Sentiasa bergerak.** Latar mengalir (parallax 2–3 lapis, looping), ada
   garis kelajuan, percikan/debu/asap zarah, subjek sendiri bergoyang
   halus. Tiada satu saat pun yang diam sepenuhnya — malah semasa angka besar
   sedang dibaca.
3. **Angka ialah prop pentas, bukan overlay.** Angka besar berdiri dalam
   dunia (di belakang subjek, dengan kedalaman parallax), lalu subjek
   MELINTAS DI HADAPANNYA dan menyapu angka itu keluar. Angka yang berubah
   (35 → 43) berputar seperti odometer di tempat, bukan fade in/out.
4. **Sudut pandang bertukar, subjek kekal di tengah.** Sisi → hadapan
   (head-on) → condong mengikut selekoh (seluruh dunia di-rotate 8–15°) →
   atas (top-down). Pertukaran sudut = pertukaran babak; tidak perlu cut.
5. **Perubahan palet = perubahan tempo.** Apabila cerita meningkat (kelajuan,
   bahaya), latar bertukar warna dalam 0,3 saat + blur gerakan; subjek kekal.
   Kembali ke palet awal apabila tempo turun.
6. **Perbandingan kekal dalam dunia yang sama** (angka pembanding
   berdiri pada latar, objek pembanding lalu di laluan lain), bukan skrin
   dibelah jadi panel — membelah skrin terasa "templat" dan menghentikan
   dunia.
7. **Teks hanya dua peringkat: angka besar + label dunia.** Tanpa sarikata
   (lihat "Default yang sering disangka salah"); tiada kicker/body/lencana.

Resipi teknikal (HTML + GSAP):

- Wira = beberapa lapisan PNG (badan, kepala/topi keledar, kenderaan, bayangan)
  dalam satu `#hero` supaya setiap bahagian boleh ada goyangan sendiri
  (`yoyo` ±6–10 px dengan tempoh berbeza) + `#hero` di-nudge ±25 px.
- Latar = 2–3 strip lebar (`width:300%`) yang di-`x` looping
  (`repeat:-1`, `ease:'none'`); kelajuan lapisan belakang ½ daripada hadapan.
  Tukar "tempat" dengan menukar isi strip semasa berada di luar frame.
- Angka dunia: elemen pada lapisan `.deep` (skala .9, gerak ¾ kelajuan
  latar hadapan) supaya subjek yang di hadapan menutupnya semasa melintas.
  Odometer: dua `<span>` bertindan dalam `overflow:hidden`, tween `y`.
- Tukar sudut: sediakan 2–3 set gambar wira (sisi/hadapan/atas) yang
  di-generate satu batch dengan gaya sama; semasa tukar, whip 0,25 saat
  (blur gerakan arah + anjak 60 px) lalu set seterusnya sudah bergerak.
- Selekoh: `rotate` seluruh `#world` 8–15° selama 1,5 saat, subjek turut
  condong sedikit lebih banyak (lead 3–5°).
- Palet: semua warna melalui CSS variable; tween `--bg`, `--ink` dengan gsap
  (registerPlugin tidak perlu; tween objek lalu `style.setProperty`).
- Objek dunia diberi `t0` (masuk) dan `t1` (dibuang) supaya gunung/portal
  yang sudah "ditembusi" tidak kekal dilukis di hadapan subjek.
- Menyembunyikan satu view dengan `visibility:hidden` TIDAK menyembunyikan
  anak SVG yang mempunyai atribut `visibility="visible"` sendiri — atribut anak
  mengalahkan induk, objeknya "tembus" ke view lain (penanda peta muncul di
  atas kereta api sisi, dan kelihatan kabur kerana view lama masih berpenapis).
  Untuk memaparkan anak, BUANG atributnya (`removeAttribute('visibility')`),
  jangan set 'visible'.
- Bangunan/platform yang "terapung": kanopi + tiang nipis sahaja tanpa dinding di
  belakang subjek dan lantai di hadapan roda. Beri dinding berjendela pada lapisan
  belakang dan lantai platform pada lapisan hadapan yang menutup bogie.
- Kumpulan SVG yang diskalakan/diputar daripada titik (0,0) tempatannya (kereta api
  yang menghampiri, subjek yang condong): tulis atribut `transform` terus
  (`translate(x y) scale(s)`), jangan `gsap.set` — `transformOrigin` GSAP
  diukur daripada kotak sempadan elemen dan `svgOrigin` daripada koordinat global,
  sehingga objek melompat atau hilang apabila kecil.
- Saiz teks tetap mengikut peraturan "Kebolehbacaan di telefon".

**Sudut pandang WAJIB bertukar.** "Subjek dari sisi + teks" dari awal
hingga akhir terasa statik dan membosankan walaupun latar mengalir dan kamera
bergerak. Peraturan: tiada tiga babak berturut-turut dengan
sudut yang sama, dan setiap fakta baharu idealnya mendapat "instrumen" sendiri.
Katalog sudut yang sudah terbukti (semua vektor, semua daripada rig yang sama):

| Fakta | Sudut / instrumen |
|---|---|
| pembuka & penutup | sisi (sauh visual — hanya di sini subjek boleh "sekadar lalu") |
| kelajuan | kabin pemandu: jarum meter laju menyapu + angka digital turut, landasan mengalir pada cermin hadapan |
| laluan / jarak / titik henti | simulasi peta: laluan dilukis, penanda berjalan, titik pop, kamera zoom awal → seluruh laluan |
| rupa bumi / terowong / cerun | profil ketinggian (graf kontur), laluan memotong bukit, terowong sebagai segmen berongga, yang terpanjang disorot lalu di-zoom |
| perbandingan masa | perlumbaan di peta: tiga penanda bertolak serentak pada laluan masing-masing, satu jam perjalanan berjalan, pemenang tiba ketika yang lain baru ¼ jalan — bukan panel |
| bilangan / kapasiti | dalaman: lorong kabin perspektif, deretan kerusi menyala berturutan, tingkap dengan pemandangan mengalir |
| kedekatan / skala | pandangan hadapan: subjek menghampiri dari titik lenyap sehingga memenuhi frame |

Urutan yang sedap: sisi → kabin → peta → profil → perlumbaan peta → hadapan →
dalaman → sisi. Setiap view = satu `<div class="view">` berisi SVG
sendiri, ditukar dengan whip (blur + anjak 0,3 saat); render setiap view tetap
fungsi tulen daripada masa & jarak dunia yang sama, jadi penyegerakan VO tidak
terganggu semasa view ditukar.

Pemecah kebosanan paling murah jika hanya sempat satu: **simulasi peta
laluan**. Peta vektor bergaya (garis pantai, sungai, empangan, ikon gunung, lebuh raya
nipis, blob bandar, kompas + skala), laluan dilukis dengan
`stroke-dasharray = panjang` dan `dashoffset` mengikut kemajuan; penanda
subjek bergerak melalui `getPointAtLength` dan diputar mengikut tangen;
stesen/titik "pop" (scale 0→1 dengan sedikit overshoot) apabila kemajuan
melepasi pecahan panjangnya; kamera peta bermula zoom 2–2,5× pada titik awal,
mengikut penanda, lalu melonggar ke seluruh laluan (`translate(pusat)
scale(z) translate(-cx -cy)` dikira daripada kemajuan). Angka jumlah (jarak,
masa) muncul selepas zoom out. Tanpa ini, "subjek + teks" dari awal
hingga akhir tetap terasa statik walaupun latar mengalir.

Kamera sisi juga mesti "bernafas": rangkaian keyframe
`[t, zoom, cx, cy]` (tolak masuk 1,06–1,12× pada momen penting: angka
besar, portal terowong, ketibaan) + ayunan ±0,6 % perlahan, dikenakan
pada satu `<g>` pembungkus isi SVG — bukan pada teks HTML yang melekat pada
kamera.

Perangkap: jika wira bertukar gambar setiap babak (pose baharu, warna baharu),
kesan "satu subjek" hilang — kekalkan siluet, warna, dan kedudukan dalam frame. Dan
jangan hentikan latar untuk membaca teks; perlahankan ke 40 % sahaja.
