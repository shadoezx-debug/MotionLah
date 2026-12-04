# Teknik — resipi kesan yang sudah teruji

Semua resipi dinyatakan secara generik; nombor ialah titik permulaan yang terbukti sedap,
bukan hukum. Font, warna dan kandungan sentiasa milik jenama pengguna.

## Kandungan

1. Tipografi hidup (split per huruf, penekanan & sorotan pilihan, arah berselang-seli) + 1b. Kontras latar
2. Motion blur berarah (pembeza utama daripada "web animation")
3. Kamera: push-through (pilihan, bermotivasi)
3b. Saiz shot: kamera ke elemen (wide ↔ medium close-up ↔ close-up)
4. Kamera: pan 3D menyusur ayat per perkataan
4b. Transisi antara babak — hierarki yang betul
5. Light leak transisi
6. Glow yang betul (dan bila tidak)
7. Latar Three.js: nebula, habuk, grid, ornamen 3D, bloom
7b–7d. Latar cerah & pertukaran, gerak latar, permukaan latar (termasuk grainy gradient)
7e. Menu gaya render objek (flat, clay, glossy, kaca, isometrik, emas, garis neon)
8. Tile ikon & mockup UI
9. Penaipan & nombor hidup yang deterministik
9b. Video sebagai layer footage (clip, segerak timeline, export)
10. Perangkap (bug yang pernah berlaku)

---

## 1. Tipografi hidup — resipi yang berjaya vs yang gagal

Dua corak yang kerap muncul. Opener A terasa kaku: setiap
tajuknya HURUF BESAR SEMUA, satu font lebar berat 800, sentiasa di tengah, masuk
dengan stagger huruf yang sama, tanpa sebarang penekanan, tanpa variasi saiz.
Opener B terasa hidup: ayat sentence case berat 500, SATU perkataan kunci
per ayat di dalam pill yang mengembang dari kiri + sparkle, tanda baca
muncul berasingan selepasnya, saiz dan arah masuk berselang-seli setiap babak,
sebahagian ayat diletakkan berhampiran objeknya (bukan sentiasa di tengah), dan
babak gelap bersilih ganti dengan babak cerah. Resipi B:

> **Peringatan bentuk.** Dalam opener B, sorotannya berupa pill biru yang
> mengembang dari kiri dengan bintang kecil (sparkle) di sudutnya. Itu
> TANDA TANGAN projek itu, bukan peraturan. Yang menjadi peraturan hanya: ayat
> mempunyai penekanan. Sorotan perkataan ialah SATU cara dan PILIHAN — banyak opener
> yang bagus tanpa sorotan langsung (perkataan demi perkataan malap → penuh, saiz,
> jeda, ikon/UI di sebelah perkataan). Jika dipakai, BENTUK dipilih dalam style brief
> dan konsisten dalam satu video, tidak wajib pada setiap ayat; ORNAMEN
> (bintang, titik, garis kilat) pilihan dan diturunkan daripada bentuk jenama.
> Dua projek berbeza dengan pill + bintang yang sama = menyalin kulit.

**Menu penekanan** (pilih satu per video; `tanpa` ialah pilihan yang sah):

| Varian | Rasa | Sesuai untuk |
|---|---|---|
| `tanpa` — tiada satah/garis; perkataan demi perkataan malap → penuh, saiz, jeda, atau ikon/UI di sebelah perkataan | tenang, produk yang bercakap | SaaS, AI, jenama minimal, pengumuman ciri |
| `pill` — blok warna mengembang dari kiri | tegas, produk digital | app, SaaS, tech |
| `under` — garis bawah tebal melukis dari kiri | editorial, tenang | kewangan, produktiviti, kewartawanan |
| `marker` — conteng penyerlah senget, sedikit lut sinar | mesra, manusiawi | pendidikan, komuniti, kulinari |
| `box` — kotak garis nipis melukis keliling | teknikal, tepat | developer tools, perkakasan |
| `color` — hanya warna perkataan berubah, tanpa satah | mewah, minimal | fesyen, hartanah, automotif |
| `strike` — garis lorek kemudian perkataan pengganti muncul | ironi, sebelum/selepas | promo "bukan X, tetapi Y" |

**CSS**
```css
.line{font-size:112px;font-weight:500;letter-spacing:-.015em;color:#fff;white-space:nowrap;
  text-shadow:0 4px 28px rgba(0,0,0,.5);line-height:1.1;opacity:0}
.line.sm{font-size:74px}.line.md{font-size:92px}.line.lg{font-size:128px}
.line.xl{font-size:150px;font-weight:600;letter-spacing:-.02em}
.line.ink{color:var(--ink-dark);text-shadow:none}          /* versi untuk babak cerah */
.wd{display:inline-block;white-space:nowrap}
.ch{display:inline-block;will-change:transform,opacity,filter;opacity:0}
.txt2{display:inline-block;opacity:0}                        /* tanda baca PILIHAN: hanya jika ayat memang bertanda baca */
/* perkataan sorotan: .hl + satu varian bentuk; <i> ialah satah/garis yang dilukis */
.hl{position:relative;display:inline-block}
.hl i{position:absolute;transform:scaleX(0);transform-origin:0 50%}
.hl-t{position:relative;opacity:0}
.hl.pill{padding:.02em .24em .04em;border-radius:.26em}
.hl.pill i{inset:0;border-radius:inherit;background:linear-gradient(95deg,color-mix(in srgb,var(--accent) 70%,#000),var(--accent) 60%,var(--accent-lit))}
.hl.pill .hl-t{color:#fff}
.hl.under i{left:0;right:0;bottom:-.04em;height:.14em;border-radius:.07em;background:var(--accent)}
.hl.marker i{left:-.1em;right:-.1em;top:.5em;bottom:-.02em;background:var(--accent);opacity:.55;transform:scaleX(0) rotate(-1.5deg)}
.hl.box i{inset:-.06em -.14em;border:.04em solid var(--accent);border-radius:.12em;background:none}
.hl.color .hl-t{color:var(--accent)}      /* tanpa <i> */
/* ornamen PILIHAN — hanya jika bentuk jenama memintanya; gantikan path dengan bentuk jenama */
.hl-orn{position:absolute;width:.46em;height:.46em;right:-.22em;top:-.24em;fill:var(--accent-lit);opacity:0}
```

**Markup** — hanya `.txt` yang di-split per huruf; sorotan dan tanda baca
mempunyai tween sendiri (contoh varian `under`, tanpa ornamen):
```html
<h1 class="line md"><span class="txt">Penat menaip</span>&nbsp;<span class="hl under" id="hl-a"><i></i><span class="hl-t">caption</span></span>&nbsp;<span class="txt">satu-satu</span><span class="txt2">?</span></h1>
```

**JS** — empat pintu masuk/keluar + pill + tanda baca:
```js
const inUp  =(ch,el,at,{dur=.8,st=.024}={})=>{tl.fromTo(ch,{opacity:0,yPercent:60,scaleY:1.45},{opacity:1,yPercent:0,scaleY:1,duration:dur,ease:'power4.out',stagger:st,immediateRender:false},at);blurTween(tl,el,at,30,0,dur,VERT);};
const inLeft=(ch,el,at,{dur=.75,st=.02}={})=>{tl.fromTo(ch,{opacity:0,xPercent:-45},{opacity:1,xPercent:0,duration:dur,ease:'power4.out',stagger:st,immediateRender:false},at);blurTween(tl,el,at,50,0,dur,{ease:'power4.out'});};
const outUp =(ch,el,at,{dur=.4,st=.01}={})=>{tl.to(ch,{opacity:0,yPercent:-70,duration:dur,ease:'power2.in',stagger:st},at);blurTween(tl,el,at,0,45,dur+.1,{ease:'power2.in',...VERT});};
const outLeft=(ch,el,at,{dur=.4,st=.01}={})=>{tl.to(ch,{opacity:0,xPercent:-60,duration:dur,ease:'power2.in',stagger:st},at);blurTween(tl,el,at,0,55,dur+.1,{ease:'power2.in'});};
/* mark(): melukis satah/garis sorotan apa pun varian bentuknya, kemudian memunculkan perkataannya; ornamen hanya jika ada */
const mark=(hl,at)=>{const i=$('i',hl);if(i)tl.fromTo(i,{scaleX:0},{scaleX:1,duration:.5,ease:'power3.out',immediateRender:false},at);
  tl.fromTo($('.hl-t',hl),{opacity:0,yPercent:60},{opacity:1,yPercent:0,duration:.7,ease:'power4.out',immediateRender:false},at);
  const orn=$('.hl-orn',hl);if(orn)tl.fromTo(orn,{opacity:0,scale:.2,rotate:-40},{opacity:1,scale:1,rotate:0,duration:.5,ease:'back.out(2)',immediateRender:false},at+.22);};
const popDot=(el,at)=>tl.fromTo(el,{opacity:0,yPercent:60},{opacity:1,yPercent:0,duration:.5,ease:'power4.out',immediateRender:false},at);
```
Urutan satu ayat dengan sorotan: `inUp(ch)` → 0,4–0,6 saat kemudian `mark(hl)` →
`popDot(txt2)` 0,25 saat selepasnya — HANYA jika ayatnya memang bertanda baca. Tanpa
sorotan: pintu teks sahaja (cth. per perkataan atau malap → penuh); buang span `.hl`, dan buang
`.txt2` jika ayat tidak bertanda baca (default untuk tajuk dan dakwaan).

**Peraturan keras tipografi (daripada kegagalan A):**
1. Sentence case, berat 500–600. HURUF BESAR SEMUA + berat 800 + font lebar
   hanya untuk SATU babak penekanan, bukan semua.
2. Sorotan perkataan PILIHAN — diputuskan dalam style brief, bukan bawaan. Jika
   dipakai: bentuk daripada menu di atas, satu bentuk per video, tidak wajib pada
   setiap ayat, berbeza daripada projek sebelumnya; ornamen bukan default.
   Jika tidak: penekanan daripada urutan perkataan, saiz/berat, malap → penuh, jeda,
   atau objek di sebelah perkataan. Yang ditolak tetap ayat mendatar tanpa
   sebarang penekanan.
3. Dua babak berturut-turut tidak boleh sama dalam: saiz (sm/md/lg/xl),
   arah masuk (inUp/inLeft), posisi (tengah / dekat objek / kiri-atas).
4. Ayat panjang dipecahkan dua baris dengan berat berbeza (500 kemudian 600),
   atau baris kedua jadi `.txt2` yang pop menyusul.
5. Tajuk, dakwaan dan frasa pendek DEFAULT TANPA NOKTAH (terutama ≤ 4 perkataan atau satu
   baris). Tanda baca hanya jika mengubah makna atau irama: `?` untuk soalan
   sebenar, noktah untuk gaya dua ayat pendek berturut-turut yang disengajakan, `!`
   sangat jarang. Gayanya diputuskan sekali dalam style brief dan konsisten. Jika dipakai,
   tanda baca ialah elemen berasingan yang muncul terakhir (`.txt2` + `popDot`) — tetapi
   jangan tambah noktah hanya kerana resipinya ada `popDot`.
6. Teks yang melekat pada objek (mockup, kad) diposisikan di sisinya
   (`.pos` + left/top), bukan dipaksa ke tengah di atas objek.

## 1b. Kontras: latar tunduk pada teks

Contoh kegagalan: 96 batang cahaya putih dengan bloom additive lebih
terang daripada tajuknya → huruf putih kehilangan tepi dan latar terasa
sesak tanpa kontras. Peraturan yang boleh diukur:
- **Poket teks**: di kawasan teks, luminance latar ≤ 25 % (gelap) untuk
  teks putih, atau ≥ 80 % (cerah) untuk teks ink. Jika latar sesak,
  letakkan `.pocket` (radial-gradient gelap 55 % → lut sinar) di bawah
  teks dan nyalakan bersama teksnya.
- **Sebarang elemen latar (zarah, bentuk, tekstur, garis)**: warna diambil daripada palet sisi GELAP (bukan
  putih), opacity ≤ .35 di dalam poket teks, bilangan elemen terang yang
  kelihatan ≤ 40, saiz kecil. Bloom threshold tinggi (≥ .55) dan hanya
  untuk objek — bukan lapisan latar.
- **Ujian pantas**: tangkap frame ketika tajuk penuh, tukar ke grayscale; jika
  ada bahagian latar secerah huruf, latar terlalu sesak. Jika semua teks
  disembunyikan latar mesti terasa TENANG, bukan "menarik".
- **Irama gelap–cerah**: selang-seli babak gelap dan cerah (cth. kad
  "kertas" cerah dengan teks ink) — kontras antara babak lebih kuat
  daripada sebarang kesan di dalam babak.

## 2. Motion blur berarah — `feGaussianBlur` SVG

`filter: blur()` CSS mengaburkan ke segala arah → kelihatan "tidak fokus".
Motion blur AE mengaburkan SEARAH gerak. `feGaussianBlur` menerima
`stdDeviation="x y"` berasingan:

```js
// buat <filter> sekali per tween, lebarkan kotaknya (default memotong ekor)
f.setAttribute('x','-70%'); f.setAttribute('y','-70%');
f.setAttribute('width','240%'); f.setAttribute('height','240%');
// tween nilai 30→0 semasa masuk, 0→50 semasa keluar; paksi ikut arah gerak
blur.setAttribute('stdDeviation', `${v} ${v*0.08}`);   // gerak mendatar
```

Pasang filter semasa tween bermula, LEPAS apabila selesai (`filter:'none'`) —
elemen yang terus memakai filter SVG dirasterkan semula setiap frame, mahal.

## 3. Kamera: push-through (pilihan, bermotivasi)

Salah satu transisi daripada menu §4c — jatah ±1 per video, hanya jika ada sebab
(§4b), bukan transisi antara semua segmen. Tiga langkah pada rig `#world` (dunia utuh):

```js
const camThrough = (atCut, {push=2.0, from=1.5, inDur=.5, outDur=.95,
                            oOut='50% 50%', oIn='50% 50%'} = {}) => {
  tl.set(rig, {transformOrigin:oOut}, atCut-inDur);
  tl.to (rig, {scale:push, duration:inDur, ease:'power2.in'}, atCut-inDur);
  tl.set(rig, {transformOrigin:oIn, scale:from}, atCut);
  tl.to (rig, {scale:1, duration:outDur, ease:'power3.out'}, atCut);
};
```

- Tolak MASUK ke teks yang pergi (`power2.in` = makin laju), cut,
  tarik UNDUR daripada teks baharu yang lahir oversized (`power3.out`).
- Lompatan scale pada titik cut TIDAK kelihatan kerana berlaku semasa frame
  kosong / tertutup light leak — sengaja, ini teknik filemnya.
- `transformOrigin` menunjuk POSISI TEKS (tengah untuk hero; ~'50% 22%'
  untuk babak yang teksnya di atas) — zoom mesti menuju subjek.
- Segerak dengan kamera WebGL (`camZ`) menambah kedalaman, tetapi rig DOM
  yang membawa perasaan "kamera".

## 3b. Saiz shot — kamera ke elemen (supaya tidak statik)

"Zoom in-out" dalam motion graphic bermaksud **pertukaran saiz shot**: kamera mendekati
satu elemen yang sedang bercerita, kemudian berundur semula. Kamera bernafas beberapa peratus (§4b)
hampir tidak kelihatan — itu lapisan asas, bukan jawapan jika video terasa statik.

**Kosa kata shot** (skala dikira daripada saiz elemen, bukan nombor tetap)
- **Wide** — seluruh komposisi kelihatan; dipakai apabila banyak elemen atau teks lebar perlu
  dibaca bersama.
- **Medium close-up** — elemen utama berserta sedikit konteksnya; sasaran memenuhi kira-kira
  satu pertiga hingga separuh frame.
- **Close-up** — satu elemen atau butirannya memenuhi sebahagian besar frame; dipakai untuk
  penekanan, momen aksi, atau butiran kecil yang mesti terbaca.

**Memilih sasaran dan masa**
- Titik fokus = pusat elemen yang *sedang* bercerita: teks yang baru muncul, benda yang
  tiba, butang yang diklik, butiran yang disebut ayat. Kamera menyambut, bukan mengejar.
- Shot bertukar mengikut ketukan kandungan. Corak yang lazim: dekat ke elemen A → undur ke wide
  apabila komposisi memerlukan seluruh frame → dekat ke elemen B. Variasikan saiz; dua shot
  dengan saiz sama berturut-turut terasa mendatar.
- Dua tempo gerak: **perpindahan shot** (ringkas, ease in-out) dan **push perlahan semasa
  menahan** (lambat, ease sine) supaya hold tidak mati.
- Pada titik cut, kamera boleh terus berada di close-up tanpa tween — babak lahir dekat,
  kemudian berundur. Video pun boleh dibuka sudah dalam close-up.
- Penutup yang ditahan (logo, CTA) tetap diberi push perlahan; jangan membeku.
- Elakkan ulang-alik dekat–jauh lebih laju daripada pembaca sempat membaca atau
  melihat — memeningkan. Teks muncul selepas kamera tiba, bukan di tengah perpindahan.

**Rig**
```js
const CAM = {s:1, fx:W/2, fy:H/2};                       // skala + titik fokus (koordinat dunia)
const shot  = (at, dur, s, fx, fy, ease='power2.inOut') => tl.to(CAM, {s, fx, fy, duration:dur, ease}, at);
const cutTo = (at, s, fx, fy) => tl.set(CAM, {s, fx, fy}, at);   // lompat pada titik cut
// saiz daripada elemen: fill ≈ bahagian frame yang diisi sasaran (close-up besar, medium close-up sederhana)
const rectIn = (el, root) => { let x = 0, y = 0, n = el;
  while (n && n !== root) { x += n.offsetLeft; y += n.offsetTop; n = n.offsetParent; }
  return {x, y, w: el.offsetWidth, h: el.offsetHeight}; };          // elemen SVG: guna getBBox()
const frameOn = (el, fill) => { const r = rectIn(el, world);
  return [Math.max(1, Math.min(W * fill / r.w, H * fill / r.h)), r.x + r.w / 2, r.y + r.h / 2]; };
// dalam render(t):
function applyCam(t){
  const s = CAM.s * (1 + .01 * Math.sin(t * .7));                  // nafas halus di atas shot (pilihan)
  let tx = W/2 - CAM.fx * s, ty = H/2 - CAM.fy * s;
  tx = Math.min(0, Math.max(W - W * s, tx)); ty = Math.min(0, Math.max(H - H * s, ty));   // tepi dunia tidak tersingkap
  world.style.transform = `translate(${tx}px,${ty}px) scale(${s})`; }
// contoh: shot(T, .8, ...frameOn($('#judul'), .6)); shot(T + 2, .7, 1, W/2, H/2);
```
- Satu sistem skala per pembungkus: jika babak memakai `shot()`, jangan sekali gus men-tween
  `scale` pada `#world` daripada `breathe()`/push-through; tindihkan nafas di dalam `applyCam`.
  Starter explainer sudah ada padanannya: `look()` = shot ke titik, `home()` = wide.
- Dunia/latar mesti lebih luas daripada frame (overscan) supaya klem tepi tidak mengunci shot.

**Lapisan**
- Elemen yang merupakan sebahagian daripada dunia ikut zoom. Label, caption dan antara muka skrin
  diletakkan di lapisan skrin (HUD) di luar rig, supaya tidak membesar atau terpotong tepi.
- Kamera setempat boleh dipasang per babak (cth. mendekati kawasan klik, atau reveal yang
  ditarik undur daripada skala besar) tanpa mengganggu kamera dunia. Gegaran impact pada
  pembungkus berasingan.

**Semak**
- Tangkap pada puncak setiap shot: teks tidak terpotong tepi, tepi dunia tidak tersingkap.
- Aset raster cukup tajam untuk skala close-up (resolusi ≥ skala × saiz paparan).

## 4. Pan 3D menyusur ayat

Untuk 1 (maks 2) segmen istimewa: satu ayat LEBIH LEBAR daripada frame,
kamera menyusurinya, setiap perkataan bangun apabila dilalui.

```js
// x meletakkan pivot di tengah frame; xPercent (relatif kepada lebar ayat)
// membawa kamera — bebas daripada lebar font sebenar
tl.set(line, {x:W/2, xPercent:-6, rotateY:10});          // parent: perspective
tl.to (line, {xPercent:-94, duration:2.9, ease:'power1.inOut'});
tl.to (line, {rotateY:-10,  duration:2.9, ease:'power1.inOut'});
// perkataan: malap → terang apabila kamera lalu
tl.fromTo(words, {opacity:.2, yPercent:16, scale:.96},
  {opacity:1, yPercent:0, scale:1, duration:.55, ease:'power2.out',
   stagger: panDur/(nKata-1) * 0.95});
```

Kunci rasanya: perkataan di HADAPAN kamera malap (~20%) menunggu, perkataan yang sudah
dilalui kekal terang; `rotateY` berayun (bukan statik) supaya terasa dolly
melengkung; kamera WebGL ikut anjak `camX` searah untuk parallax latar.

## 4b. Transisi antara babak — hierarki yang betul

Dua jenis transisi yang terasa murahan: whip translasi (menyingkap gap
hitam, terbaca "tukar halaman"), dan spin/yaw/roll kejut (zoom tiba-tiba +
blur ialah bahasa preset editor video, bukan motion design). Urutan yang betul:

1. **Kamera bernafas** (asas, sentiasa aktif): rig dunia drift zoom perlahan
   `sine.inOut` ±4-5% per babak, arah berselang-seli, dirantai tanpa lompatan.
   Kamera tidak pernah diam dan tidak pernah menyentak. Nafas ini hanya lapisan
   asas — tidak terbaca sebagai "zoom in-out"; untuk itu guna saiz shot (§3b).
2. **Koreografi elemen bertindih**: elemen babak lama keluar (pantas,
   `power2.in`, blur berarah) SEMENTARA elemen babak baharu masuk — pertindihan
   masanya yang menjadikan perpindahan terasa hidup, bukan kesan kameranya.
3. **Object wipe**: ornamen (bintang/bentuk jenama) menyapu DEKAT lensa dan
   menutup frame tepat pada titik cut; babak bertukar di belakangnya. Resipi:
   posisi z ≈ (camZ - 3), skala dunia ~2× tinggi-frame-pada-jarak-itu,
   lintasan pepenjuru `power1.inOut` ~1 saat, puncak skala tepat pada cut,
   arah berselang-seli antara penggunaan. Awas tween lama yang masih menulis
   properti ornamen yang sama — ia membunuh wipe (semak pertindihan masa).
4. **Zoom bermotivasi**: push-through sebagai TRANSISI (jatah ±1 per video) HANYA
   jika ada sebabnya — menyelam ke skrin mockup, masuk ke lubang logo. Zoom tanpa
   motivasi terasa kesan kejut. Jatah ini khusus untuk zoom transisi: kamera yang mendekati
   kawasan UI yang sedang diklik kemudian berundur semula ialah bahasa demo, bukan kesan
   kejut, dan tidak dikira jatah (§8 "Kamera mengikut interaksi UI").

Element-driven exit kekal resipi bagus: elemen lama terbang MELEPASI lensa
(scale ~2.2 + blur + stagger), kamera hanya menyusul halus (tanpa lompatan).

### 4c. Menu transisi — bukan blok segi empat yang menyapu

Kegagalan yang lazim: "object wipe" berupa blok warna rata gergasi yang
melintas serong terasa pelik dan murah, dan mudah berulang jika contoh menyebut
wipe objek dahulu. Opener yang berjaya memakai kedalaman: push-through 3D, kad kaca yang berputar masuk, tile
yang `rotateY` dari kedalaman, elemen yang melepasi lensa dengan ketebalan.
Pilih daripada menu ini; dalam satu video minimum DUA jenis, minimum SATU yang
berkedalaman (3D/perspektif), dan wipe paling banyak dua kali:

| # | Transisi | Cara | Rasa |
|---|---|---|---|
| 1 | Push-through 3D | `camThrough` + lapisan dengan `translateZ` berbeza (perspective 1400px) sehingga lapisan depan lalu lebih laju | menyelam ke dunia |
| 2 | Kad/objek berputar masuk (`rotateY` −35° → 0, `perspective`) | objek seterusnya datang dari kedalaman sambil berputar, yang lama pergi sebaliknya | premium, taktil |
| 3 | Objek melepasi lensa dengan KETEBALAN | logo ekstrusi/kad kaca/tile 3D (bukan segi empat rata) membesar 1 → 2,5×, blur berarah, frame tertutup seketika | sinematik |
| 4 | Sapuan cahaya (light leak / bloom through) | cahaya menutup 40–60 % frame pada titik cut, bukan 100 % | lembut |
| 5 | Mask reveal melalui bentuk jenama | babak baharu kelihatan melalui lubang berbentuk logo/huruf yang membesar (`clip-path`/`mask`) | jenama kuat |
| 6 | Whip dengan blur berarah | dunia beranjak 120–200 px + blur 18 px, 0,3 saat, ke arah yang bertukar | bertenaga |
| 7 | Rack focus / kedalaman | babak lama diblur & dikecilkan ke belakang, babak baharu tajam dari depan | naratif |
| 8 | Koreografi bertindih tanpa cut | elemen lama keluar pantas manakala elemen baharu sudah masuk; kamera bernafas terus | mengalir |
| 9 | Tukar latar di sebalik #1–#5 | pertukaran gelap↔cerah/blok warna berlaku semasa frame tertutup | segmen baharu |

Ditolak sebagai default: segi empat/blok warna rata yang menyapu penuh
frame, garis nipis menyapu, dan satu jenis transisi yang diulang pada semua
cut. Wipe dibenarkan hanya jika objeknya bermakna dan mempunyai kedalaman (kad
kaca, logo ekstrusi, tile), bukan satah rata.

Transisi tanpa cut yang dibawa objek (benda babak baharu menjadi wipe, keluar dari
skrin, match cut bentuk + tukar gaya render, tarik undur menyingkap destinasi, tangan
penjemput, menembusi simbol, perarakan menolak, putar nipis → kad warna membuka,
halaman naik bertindan, titik tumbuh, bekas mekar/mengecut, hasil menjauh jadi
ayat, zoom ke potongan UI, malap kemudian bertukar, padam-taip) ada dalam `opener-konsep.md` → "Menu transisi yang
dibawa benda". Medan warna palet yang MENJADI latar babak seterusnya — logo kekal di
tempat dan berbalik warna pada garis medan — bukan blok hiasan yang lalu: dibenarkan,
paling banyak dua kali per video.

## 5. Light leak transisi

Bukan garis cahaya menyapu (kelihatan murahan), tetapi bola cahaya lembut yang
meresap dari tepi, bersilih ganti kiri/kanan:

- div bulat ±2400px, radial-gradient teras terang → lut sinar, `blur(64px)`,
  `mix-blend-mode:screen`, **di lapisan PALING ATAS** (di atas vignette;
  ia cahaya di hadapan lensa, bukan properti dunia)
- masuk `sine.in` 40% tempoh → keluar `sine.out` 60%; drift pepenjuru perlahan
- warnakan mengikut aksen jenama

## 6. Glow yang betul

Pelajaran yang mahal: **glow pada semua tajuk = teks kusam dan murahan**.

- Tajuk: putih penuh + `text-shadow: 0 4px 28px rgba(0,0,0,.5)` sahaja
  (drop shadow kebolehbacaan, bukan glow).
- Glow disimpan untuk OBJEK produk: tile/kad (rim border terang + inner glow
  naik dari bawah), mockup, ornamen, bar spektrum — objek yang memang ada dalam konsep.
- Elemen realistik (baris app store, butang) TANPA glow langsung —
  makin realistik elemennya, makin salah glow-nya.
- Bloom WebGL: `threshold ≥ 0.5`. Threshold rendah menyebabkan latar ikut mekar
  dan seluruh frame putih (sudah pernah berlaku).

## 7. Latar Three.js

Lapisan dari belakang ke depan, semuanya diikat `state`:

- **Nebula**: plane fbm-noise shader, `NormalBlending` (JANGAN additive —
  bertindan melalui bloom → putih), gradasi menegak: `exp(-((y-0.02)*3.4)^2)`
  menyalakan horizon, atas dimalapkan ~70%. Ini penawar "latar flat".
- **Habuk**: 1000–1500 `Points`, saiz ∝ 1/z, kelip melalui sinus per-seed.
- **Grid lantai**: shader `fwidth`-antialiased, fade JAUH sebelum horizon
  (garis yang bertemu di horizon bertindan jadi jalur terang memotong teks);
  kelegapan per babak 0.2–0.6, jangan lebih.
- **Ornamen 3D** (bintang ✦, bentuk jenama): `Shape` + lengkung cekung →
  `ExtrudeGeometry` + bevel, `MeshStandardMaterial` + DirectionalLight —
  Basic material kelihatan flat, dan flat = PPT. Goyangkan paksi Y dengan
  sinus ±0.55 rad, JANGAN putar penuh (benda leper dilihat dari sisi =
  sebatang garis). Satu ornamen "hero" melintas pantas semasa transisi.
- **Tunnel/rush**: zarah PENDEK (len 0.8–2.5), warna gelap-sederhana,
  ≤300 biji, kelegapan ≤0.6 — versi garis panjang putih terlalu sesak
  dan menjadikan teks tidak kontras.
- **Bloom**: `UnrealBloomPass(strength .75–.95, radius .7, threshold .52)`,
  + denyut kecil mengikut beat.
- **Kamera WebGL**: dolly `camZ` per babak + handheld sway sinus lambat +
  shake beat melalui sinus frekuensi tinggi.

Gradient tambahan yang murah: div `mix-blend-mode:screen` berisi
radial-gradient aksen di bawah-tengah, DI DALAM rig `#world`.

## 7b. Latar cerah & pertukaran latar antara babak

Latar WebGL gelap dalam §7 hanya satu bahasa. Salah satu opener yang diterima
menukar latar mengikut segmennya: dasar gelap untuk masalah → cerah
untuk penyelesaian → kembali gelap untuk penekanan → blok warna untuk CTA. Itu
CONTOH, bukan templat: cerah boleh jadi gradien lembut dua warna palet,
warna pastel flat dengan blob, blok warna solid, kertas bertekstur, atau foto
dengan gradasi. Resipi versi cerah (kertas dan gradien memakai CSS yang
sama, cukup tukar `background`):

```css
.paper{position:absolute;inset:0;opacity:0;visibility:hidden;
  background:linear-gradient(180deg,#F7FAFF 0%,#EEF4FF 55%,#E6EEFF 100%)}
.paper .b{position:absolute;border-radius:50%;pointer-events:none}          /* blob warna lembut, ikut palet */
.paper .b1{left:-260px;top:-380px;width:1100px;height:1100px;background:radial-gradient(circle,color-mix(in srgb,var(--accent-lit) 38%,#fff) 0%,transparent 68%)}
.paper .b2{left:1180px;top:520px;width:1000px;height:1000px;background:radial-gradient(circle,color-mix(in srgb,var(--accent) 22%,#fff) 0%,transparent 66%)}
.line.ink{color:#0B1B33;text-shadow:none}                                    /* teks untuk latar cerah */
```
```js
/* tukar latar DI SEBALIK cut/wipe: frame sedang tertutup, lompatan tidak kelihatan */
tl.set('#paper',{autoAlpha:1},atCut); tl.to('#gl',{opacity:0,duration:.25},atCut);
tl.to('.vignette',{opacity:.35,duration:.4},atCut); tl.to('.bgfx',{opacity:0,duration:.25},atCut);
tl.to('.paper .b',{x:60,y:-40,duration:3,ease:'sine.inOut',yoyo:true,repeat:1,stagger:.4},atCut); // blob hidup
/* pada t=0 (loop): pulihkan semuanya */
tl.set('#paper',{autoAlpha:0},0); tl.set(['#gl','.vignette','.bgfx'],{opacity:1},0);
```
Bila bertukar: bila-bila masa diperlukan, dirancang dalam style brief — mood
atau topik segmen berubah (masalah → penyelesaian, dakwaan → produk, isi → CTA),
jenama berwarna-warni menuntut irama warna (medan warna palet bersilih ganti), atau
aksi di skrin mengubahnya (toggle dinyalakan, benda menutup lensa, ikon
membesar memenuhi frame). Bumper pendek atau opener satu mood boleh satu
warna latar, tetapi latar itu tetap BERGERAK (§7c) — latar pegun ditolak.
Yang tidak sah: latar yang tidak pernah dipertimbangkan (gelap automatik
kerana starter-nya gelap) dan pertukaran tanpa pencetus. Jika bertukar: pada
titik cut/ketukan, di sebalik wipe/benda (camThrough/wipe/leak), atau sebagai
akibat aksi di skrin — tidak pernah cross-fade tanpa sebab; teks tukar
varian (`.ink`) dan poket gelap (`.pocket`) dimatikan di babak cerah;
vignette diringankan (0,3–0,4), bloom WebGL dimatikan. Gradien cerah
contoh: `background:linear-gradient(160deg,color-mix(in srgb,var(--accent-lit) 30%,#fff),#fff 55%,color-mix(in srgb,var(--accent) 14%,#fff))`.

## 7c. Menu gerak latar — "gerak setiap saat" bukan bermaksud benda melintas

Kegagalan yang lazim: opener untuk produk berbeza sama-sama memakai
batang/kepingan cahaya yang meluncur ke tepi, kerana peraturan "gerak mesti
ada dalam dunia (objek melintas) setiap saat" dibaca sempit — model memilih cara
termurah kemudian mencari alasannya daripada produk. Gerak latar dipilih dalam style brief daripada
menu ini, dan mesti berbeza daripada projek sebelumnya:

| # | Bahasa gerak latar | Rasa | Catatan |
|---|---|---|---|
| 1 | Latar bertekstur + kamera bernafas + satu gerak halus (tint/cahaya/grain beranjak perlahan) | tenang, mahal | pilihan paling tenang yang masih sah; latar yang benar-benar pegun ditolak |
| 2 | Gradien besar yang berpindah/berputar perlahan (2–3 warna palet) | lembut, moden | `background-position`/sudut di-tween 8–15 saat |
| 3 | Blob warna terapung (2–4 bulatan blur) | mesra, ringan | ikut palet; drift ±60 px, 4–6 saat |
| 4 | Grain/tekstur kertas yang hidup (offset mask per frame daripada t) | organik, cetak | jangan noise rawak — offset daripada `t` |
| 5 | Sapuan cahaya SEKALI per segmen (light sweep) | premium | bukan sapuan berterusan |
| 6 | Bentuk geometri besar (bulatan/garis/logo negatif) berputar 20–40 saat per pusingan, 2 lapis parallax | jenama, kuat | bentuk daripada logo/tema |
| 7 | Zarah NAIK perlahan (habuk, gelembung, percikan) | hangat, hidup | bukan mendatar; opacity ≤ .35 di poket teks |
| 8 | Grid/corak yang bernafas (skala/opacity 1.0↔1.04, 6–10 saat) | teknikal, tepat | tanpa scroll |
| 9 | Teks hantu gergasi beranjak perlahan di belakang | editorial | kontras rendah ≥ .12, satu gaya |
| 10 | Foto/ilustrasi tema dengan Ken Burns + parallax 2 lapis | naratif | perlukan gradasi gelap di sisi teks |
| 11 | Aliran mendatar (streak/lane/range/hujan zarah) | kelajuan, data | HANYA jika tema = kelajuan/aliran; sudah dipakai dua projek berturut-turut → elakkan kecuali dengan cara yang jelas baharu |
| 12 | Medan warna palet bersilih ganti (sapuan/snap 0,15–0,3 saat, dicetus benda, aksi UI, atau ketukan) | pop, bertenaga | untuk jenama berwarna-warni; setiap medan diisi bentuk flat/objek yang bergerak |

Peraturan: satu bahasa per opener (boleh dua jika latar bertukar antara
segmen), ditulis dalam style brief pada baris "gerak latar", berasingan daripada
"tanda tangan gerak" (yang menggerakkan OBJEK/teks, bukan latar). Menu ini
juga terpakai untuk latar WebGL §7: nebula yang berdrift perlahan + kamera bernafas
ialah #1, habuk naik ialah #7; "tunnel/rush" ialah #11. Latar tidak pernah
pegun di mana-mana babak; pertukaran warna latar (§7b) boleh ditambah di atas
mana-mana bahasa gerak.

## 7d. Menu permukaan latar — gradien, cahaya, tekstur (jangan flat)

"Gelap ≤ 25 % / cerah ≥ 80 % di bawah teks" ialah peraturan POKET TEKS,
bukan arahan menjadikan seluruh latar flat satu warna. Opener yang diterima
memakai latar yang kaya: gelap dengan glow radial di horizon, cerah dengan
gradien lembut dan blob warna palet. Menu (semuanya daripada token palet; nilai
bebas diubah):

```css
/* a. glow horizon (gelap) */ background:radial-gradient(70% 42% at 50% 108%,color-mix(in srgb,var(--accent) 34%,transparent),color-mix(in srgb,var(--accent) 12%,transparent) 48%,transparent 70%),linear-gradient(180deg,#05060a,var(--base) 60%,#0b1020);
/* b. duotone pepenjuru  */ background:linear-gradient(160deg,color-mix(in srgb,var(--accent) 55%,#000) 0%,var(--base) 45%,color-mix(in srgb,var(--accent-lit) 30%,#000) 100%);
/* c. mesh cerah (blob)  */ background:#F7FAFF; + 3–4 <i> radial-gradient(circle,color-mix(in srgb,var(--accent-lit) 38%,#fff),transparent 66%) bersaiz 800–1200 px, drift ±60 px
/* d. spotlight + tint   */ background:radial-gradient(55% 60% at 50% 40%,color-mix(in srgb,var(--accent) 18%,var(--base)),var(--base) 75%);
/* e. langit berlapis    */ background:linear-gradient(180deg,#cfe0f5 0%,#f5efe3 100%); + jalur warna nipis 2–3 lapis dengan opacity .2–.4
/* f. tekstur + tint     */ kertas/grain (feTurbulence) di atas a/b/c dengan mix-blend-mode:multiply/overlay, opacity .1–.3
/* g. grainy gradient    */ gradien tepu 2–3 warna pada BENTUK dan latar + lapisan butiran halus di atas semuanya (resipi di bawah)
```
Peraturan: flat satu warna hanya untuk arah "poster color-block" (diberi
grain/tekstur halus) dan "flat pop berfoto" (medan flat sah kerana bertukar
pantas dan sentiasa diisi bentuk flat/objek yang bergerak). Setiap latar ada ≥ 2 lapisan (dasar + cahaya/
tekstur/blob). Warna latar daripada palet tema, bukan hitam/putih tulen.

### Grainy gradient (gradien berbutir)

Istilah popularnya *grainy gradient* atau *noisy gradient*: gradien warna tepu yang
lembut ditambah butiran halus sekata. Butiran menjadikan gradien terasa cetak/analog, dan
sekali gus menjadi dither yang mencegah banding (garis tangga) apabila video dimampatkan.

**Ciri gaya**
- Gradien diletakkan PADA BENTUK, bukan hanya pada latar: bulatan, lengkung, lubang,
  kelopak, lapisan sepusat. Setiap bentuk bercahaya dari dalam kemudian pudar ke warna
  dalam/gelap; tepinya kekal tajam, isinya lembut.
- Palet 2–3 warna yang berjauhan (cth. biru ↔ oren, teal ↔ krim, ungu ↔ merah jambu) di
  atas dasar gelap atau warna dalam.
- Butiran monokrom halus di seluruh frame (latar DAN objek), intensiti sama pada cerah
  dan gelap — bukan bintik besar, bukan habuk.
- Gerak tenang: lapisan membuka/berputar perlahan, kamera menembusi lubang bentuk, satu bola
  cahaya kecil memandu mata.

**Resipi**
```html
<svg width="0" height="0" style="position:absolute"><filter id="grain" x="0" y="0" width="100%" height="100%">
  <feTurbulence type="fractalNoise" baseFrequency=".8" numOctaves="3" stitchTiles="stitch"/>
  <feColorMatrix type="saturate" values="0"/></filter></svg>
<div class="grain" id="grain"></div>   <!-- lapisan teratas, di atas latar dan objek -->
```
```css
.shape{background:radial-gradient(60% 60% at 50% 30%,var(--c-lit),var(--c-mid) 45%,var(--c-deep) 100%)}
.grain{position:absolute;inset:-60px;pointer-events:none;filter:url(#grain);opacity:.22;mix-blend-mode:overlay}
```
```js
/* butiran hidup yang deterministik: posisi melompat 12× sesaat daripada t, bukan Math.random */
const grainAt=t=>{const k=Math.floor(t*12);grainEl.style.transform=`translate(${k*37%60-30}px,${k*61%60-30}px)`;};
```
- Latar gelap: overlay/soft-light, opacity .15–.3. Latar cerah: multiply, opacity .08–.15.
- `baseFrequency` .65–.9 pada 1920×1080 memberi butiran 1–2 px; lebih halus daripada itu
  hilang semasa encode.
- WebGL: tambah di hujung fragment shader
  `col += (hash(gl_FragCoord.xy + floor(uTime*12.)) - .5) * .06;` — lebih ringan daripada
  filter SVG skrin penuh.
- Pratonton masa nyata berat dengan filter SVG skrin penuh: buat sekali tile noise 256 px di
  canvas kemudian guna sebagai `background-image` berulang. Untuk render per frame kedua-duanya selamat.

**Berjaga-jaga**
- Butiran dan gradien halus rosak oleh pemampatan: encode dengan `-crf 10–12 -tune grain`
  (libx264) atau bitrate tinggi, kemudian semak MP4-nya — bukan hanya pelayar. Video yang
  dimuat naik semula pada resolusi rendah kehilangan butiran dan menampakkan banding; butiran
  yang sedikit lebih besar lebih tahan.
- Poket teks tetap diuji kontras; teks kecil boleh diletakkan di atas lapisan grain supaya
  hurufnya tidak nampak kotor.
- Grainy gradient ialah kulit, bukan rangka: konsep dan transisi tetap daripada
  `opener-konsep.md`.

## 7e. Menu gaya render objek — satu keluarga per video

Objek (ikon, benda, maskot, peranti) boleh dirender dengan banyak bahasa bahan.
Pilih satu keluarga per video, atau dua jika pertukarannya dijadikan momen (bentuk flat
berputar dan rupa-rupanya benda 3D). Mencampur tanpa sebab terasa seperti kumpulan aset stok.

| Gaya render | Ciri | Cara di web | Sesuai untuk |
|---|---|---|---|
| Flat solid | isi warna rata, tanpa bayang, bentuk geometri | SVG/CSS | app pengguna, pendidikan, infografik |
| Flat + titik warna | bulatan palet pelbagai saiz bertaburan, bergerak elastik di sekitar objek | SVG + GSAP | jenama ceria, logo reveal |
| Soft 3D / clay | matte pastel, sudut membulat tebal, bayang lembut | Three.js `MeshStandardMaterial` roughness .7–.9, atau imej hasil generator | fintech mesra, pendidikan, produktiviti |
| Glossy 3D | plastik berkilat, rim light, pantulan persekitaran | `MeshPhysicalMaterial` clearcoat 1 + envMap | tech, keselamatan, gaming |
| Kaca / bola bercahaya | lut sinar, pembiasan, teras bercahaya | `MeshPhysicalMaterial` transmission 1 + bloom kecil | AI, portal, pemandu mata |
| Isometrik | sudut 30°, tanpa perspektif, blok kemas | transform isometri CSS atau kamera ortografik | hartanah, SaaS, peta proses |
| Logam/marmar realistik | PBR, kedalaman satah, gelap sinematik | Three.js PBR + HDRI + DOF, atau render/generator diimport sebagai lapisan | anugerah, mewah, acara |
| Garis neon dalam gelap | outline nipis bercahaya, lengkung/bingkai berlapis | SVG stroke + glow nipis, atau garis Three.js | tech, muzik, portal |
| Ilustrasi watak flat | tokoh vektor, warna hangat, tekstur nipis | SVG/PNG berlapis | komuniti, perkhidmatan, explainer |

- Objek realistik (logam, marmar, peranti) paling cekap dibuat sebagai imej/video daripada
  generator atau render 3D, kemudian dianimasikan sebagai lapisan (parallax, masuk/keluar, DOF
  palsu) — jangan memaksa Three.js jika hasilnya jauh di bawah.
- Gaya render ditulis dalam style brief dan berbeza daripada projek sebelumnya.

## 8. Tile ikon & mockup UI

**Tile ikon** (SATU pilihan untuk mempersembahkan ciri, bukan default — menu lengkap dalam
`opener-konsep.md`; bilangan mengikut ciri, tidak semestinya tiga): rounded-square ±210px, rim border
aksen terang 2px, inner glow naik dari bawah (radial pada 50% 115%), ikon
stroke putih 3.5–4.5 + `drop-shadow`, label 1–2 perkataan di bawah. Masuk
`back.out(1.9)` stagger 0.15.

**Mockup UI**: bezel `border-radius` besar + skrin `overflow:hidden`;
isi mockup memakai FONT & WARNA PRODUK ASAL (bukan font display) — mockup
dinilai sebagai "aplikasinya", bukan hiasan. Elemen hidup di dalamnya
(spektrum, nombor, sparkline) digerakkan daripada sumber data yang sama dengan
latar 3D supaya konsisten. Masuk sebagai OBJEK (naik dari bawah frame,
rotateY ±10–24° dengan parent `perspective`), bukan sebagai lajur layout.

**Animasi UI app/SaaS** — UI dibina daripada komponen, digunakan (kursor/jari/aksi UI), data
hidup, dan transisi yang dibawa UI (panel mekar, lencana mengecut, karusel tetingkap):
panduan layout-warna-irama dan menu gerak dalam `opener-konsep.md` bahagian "Animasi UI
untuk app & SaaS".

**Kamera mengikut interaksi UI** — supaya demo tidak statik dan jelas apa yang diklik.
UI penuh dalam frame dengan hanya kursor yang bergerak terasa seperti rakaman skrin pegun, dan
klik yang kecil tidak terbaca. Jika sesuatu klik penting untuk cerita, kamera ikut:

1. **Dekati sebelum klik**: 0,3–0,5 saat sebelum kursor tiba, kamera zoom ke kawasan sasaran
   (scale 1,4–2,2, `power2.inOut` 0,6–0,9 saat); sasaran sedikit di atas tengah frame.
2. **Klik terbaca**: kursor berhenti ±0,2 saat, butang tertekan (scale .92 → 1), sorot
   nipis pada butang; kamera hampir diam semasa klik.
3. **Ikut hasilnya**: kamera berundur ke wide atau beranjak ke panel yang berubah
   (0,7–1 saat), tidak melompat.
4. **Pilih, jangan semua**: 1–3 klik penting per babak mendapat zoom; klik lain cukup pada
   kamera wide atau pan perlahan. Babak UI yang memang tenang (dashboard dipamerkan, data
   mengisi) boleh tanpa zoom. Elakkan zoom masuk-keluar ulang-alik lebih laju daripada
   ±1,5 saat — memeningkan.
5. Halus, tanpa blur radial — berbeza daripada zoom hentak.

```js
/* ui = pembungkus seluruh UI + kursor (position:relative; transform-origin:0 0), berada di dalam
   frame ber-overflow:hidden. target = elemen di dalam ui (ui sebagai offsetParent). */
const camTo=(ui,target,at,{s=1.8,dur=.8,fy=.45}={})=>{
  const W=ui.offsetWidth,H=ui.offsetHeight;
  const cx=target.offsetLeft+target.offsetWidth/2, cy=target.offsetTop+target.offsetHeight/2;
  tl.to(ui,{x:W/2-cx*s,y:H*fy-cy*s,scale:s,duration:dur,ease:'power2.inOut'},at);};
const camWide=(ui,at,dur=.9)=>tl.to(ui,{x:0,y:0,scale:1,duration:dur,ease:'power2.inOut'},at);
/* corak: camTo(ui,btn,T-.5) → klik pada T → camWide(ui,T+.6) atau camTo(ui,panelBaru,T+.6,{s:1.3}) */
```
Kursor berada DI DALAM `ui` supaya ikut membesar bersama butangnya. Sasaran yang bersarang
dalam elemen ber-posisi lain: kira posisinya dengan menjumlahkan `offsetLeft/Top` sehingga `ui`.

## 9. Penaipan & nombor hidup (deterministik)

Penaipan untuk teks yang memang ditaip dalam dunia konsep (mesej, arahan, carian
yang menjadi inti produk) — bukan kotak input yang diletakkan dalam setiap opener.

- Penaipan: `tl.fromTo(o,{i:0},{i:n, ease:'none', onUpdate: el.textContent =
  str.slice(0, Math.round(o.i))})` — BUKAN setInterval.
- Uptime/counter: `f(t) = base + (t - tStart)`, format dalam render loop.
- Sparkline/spektrum: jumlah sinus berbeza frekuensi ke atas `t` — murah,
  kelihatan organik, dan reproducible.

## 9b. Video sebagai layer footage

Motion graphic bukan hanya imej dan shape: klip video boleh menjadi layer seperti footage
dalam After Effects — dipotong, diposisikan, di-mask, di-grade, dan dianimasikan bersama elemen
lain. Semua starter sudah membawa helper `clip()`.

**Bila video lebih kuat daripada imej**
- Gerak nyata yang menjadi bukti: rakaman skrin produk, orang menggunakan produk, proses yang
  berjalan, suasana tempat.
- Satu momen penekanan 3–8 saat — bukan pengganti seluruh motion design. Teks, nombor,
  anotasi dan transisi tetap dianimasikan di atas/sekitar klip.
- Jika imej pegun cukup menerangkan, guna imej (lebih ringan, export lebih pantas).

**Sumber klip** (ditanya kepada pengguna, sama seperti foto — `opener-konsep.md` "Foto dalam opener")
- Fail daripada pengguna (keutamaan): rakaman skrin produk, B-roll jenama, footage acara.
- Generate melalui MCP Higgsfield jika diluluskan — semak kos dahulu (klip video jauh lebih mahal
  daripada imej). Paling konsisten: generate imej dengan gaya projek, kemudian image-to-video.
- Stok berlesen. Konteks fakta (berita, sejarah, data): klip hasil generate diberi label
  "ilustrasi/rekonstruksi" — jangan dipersembahkan sebagai rakaman asli; wajah orang sebenar tidak
  di-generate.

**Format**
- MP4 H.264 (`yuv420p`, `+faststart`) atau WebM VP9; tanpa bunyi (muzik/VO kekal trek
  berasingan); 720p–1080p; potong ke bahagian yang dipakai supaya ringan.
```bash
ffmpeg -i sumber.mov -ss 2 -t 6 -vf "scale=1920:-2" -c:v libx264 -pix_fmt yuv420p -crf 20 -movflags +faststart -an assets/klip.mp4
```
- Deliverable menjadi `index.html` + folder `assets/` berisi klip; nyatakan itu kepada pengguna.

**Corak penggunaan** (animasikan PEMBUNGKUS, bukan `<video>`-nya)
- Di dalam peranti: skrin komputer riba/telefon dalam opener SaaS; kamera menembusi ke skrin.
- Di dalam bekas: kad foto, bingkai membulat, bulatan, huruf gergasi (`clip-path`/mask).
- Skrin terbelah: video di satu sisi, dakwaan/nombor di sisi lain.
- Skrin penuh dengan lapisan di atasnya: grade/tint palet (`filter` atau lapisan
  `mix-blend-mode`), vignette, teks dalam poket kontras (§1b).
- Masa: potong `in/out`, `rate` untuk slow/fast motion, `hold` untuk freeze frame akhir.
- Transisi masuk/keluar sama seperti elemen lain (wipe benda, kad membesar, match cut).

**API helper** (ada dalam semua starter, selepas baris `window.OPENER=`)
```html
<div class="clipbox" id="box1"><video id="v1" src="assets/klip.mp4" muted playsinline preload="auto"></video></div>
```
```js
clip($('#v1'), {at:4, in:1.5, out:6, rate:1, hold:false});  // at = saat timeline; in/out = potongan sumber
tl.set('#box1', {autoAlpha:1}, 4);                             // paparkan pembungkus apabila klip bermula
tl.fromTo('#box1', {scale:.8}, {scale:1, duration:1, ease:'power3.out', immediateRender:false}, 4);
```
- Isi video mengikut jam timeline: semasa dimainkan disegerakkan (dibetulkan jika beza > 0,2 saat),
  semasa scrub/pause di-seek tepat. Jangan guna atribut `autoplay`/`loop` dan jangan
  memanggil `play()` sendiri.
- `OPENER.seekFrame(t)` men-seek timeline DAN menunggu frame klip sedia; `snap.mjs` dan
  `export-frames.mjs` memakainya secara automatik, dan menunggu `OPENER.clipsReady()` sebelum bermula.
- Sembunyikan pembungkus di luar julat klip (`autoAlpha`) — di luar julat, video dijeda.

**Berjaga-jaga**
- Paling banyak 2–3 klip dipaparkan serentak; klip besar yang tidak kelihatan tetap di-decode.
- Export MP4 lebih perlahan kerana setiap frame menunggu decoder video.
- Beza ±1 frame semasa dimainkan masa nyata itu wajar; hasil export tetap tepat frame.
- Semak hasil dengan `snap.mjs` pada saat yang ada klipnya, bukan hanya dalam pelayar.

## 10. Perangkap

| Gejala | Sebab | Penawar |
|---|---|---|
| Seluruh frame putih menyala | bloom threshold rendah + additive layers | threshold ≥.5; latar NormalBlending |
| Elemen muncul mendahului animasinya | selector CSS lebih spesifik daripada state-awal `opacity:0` | jangan tulis opacity pada selector spesifik; GSAP yang beri nilai akhir |
| Suntingan JS "tak berkesan" | pelayar cache module (heuristic) | pelayan `Cache-Control: no-store` |
| Ornamen 3D jadi garis putih | benda leper diputar penuh paksi Y | goyangan sinus, bukan putaran penuh |
| Ekor blur terpotong kotak | filter region default 110% | x/y -70%, width/height 240% |
| Teks "gelap/kusam" | timbunan glow menyedut kontras | buang glow tajuk, putih penuh |
| Jalur terang memotong teks di horizon | garis grid bertindan pada titik temu | fade grid sebelum horizon |
| Scrub menghasilkan imej berbeza-beza | ada random/pengumpulan dalam render | lihat senarai larangan determinisme |
| Teks patah/lebar salah semasa split | split sebelum font dimuatkan | tunggu `document.fonts.ready` |
| Huruf/pill "flash" seketika sebelum animasi masuknya | `tl.set(el,{autoAlpha:1})` kemudian `fromTo(...immediateRender:false)` bermula beberapa frame kemudian — di antaranya elemen terpapar penuh | state awal `.ch`, `.hl-t`, tanda baca = `opacity:0` DALAM CSS, bukan hanya pembungkusnya |
| Kad kawalan/teks bergetar lebarnya semasa nombor berjalan | digit berkadar (1 lebih sempit daripada 8) | `font-variant-numeric:tabular-nums` + `min-width` pada elemen nombor |
| Screenshot scrub ketinggalan satu langkah / tidak segerak | GSAP menulis gaya secara lazy pada tick seterusnya dan kanvas menunggu rAF (yang di-throttle dalam tab tersembunyi) | sediakan `OPENER.seek(t)` = `tl.pause(); tl.time(t); gsap.ticker.tick(); render(t)` dan guna itu daripada puppeteer/konsol |
