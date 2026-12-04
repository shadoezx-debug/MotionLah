# Suara melalui ElevenLabs — voiceover setiap babak + kesan bunyi

Tambahan MotionLah. Dibaca setiap kali video menggunakan suara: explainer ber-VO,
promo dengan naratif, atau mana-mana video yang diberi kesan bunyi. Tujuannya: pengguna
cukup berbual, kemudian suara dihasilkan, disimpan, disegerakkan, dan masuk ke dalam MP4
tanpa mereka perlu menyentuh editor audio.

## 0. Urutan wajib: skrip → suara → animasi

Suara dihasilkan SEBELUM animasi dibina, bukan selepasnya. Durasi setiap klip VO
menentukan panjang setiap babak, jadi animasi terus sepadan dengan suara dan tidak perlu
retime. Membina dahulu kemudian menyesuaikan dengan VO yang datang kemudian = kerja dua
kali dan token dua kali. Retime (`explainer.md` → "Retime ke VO yang datang kemudian")
hanya untuk VO yang dirakam pengguna sendiri selepas video siap.

## 1. Pilih laluan: connector (A) atau API key (B)

Dua laluan menghasilkan fail yang sama dalam `assets/audio/`. Selebihnya (skrip, timeline,
render) sama.

| | A. Connector ElevenLabs | B. API key ElevenLabs |
|---|---|---|
| Sediakan sekali | Customize → Connectors → ElevenLabs → Connect → log masuk | buat kunci di laman ElevenLabs, simpan dalam `.env` melalui Terminal (§1B) |
| VO (`eleven_v4`, `ms`) | ✓ | ✓ |
| Kesan bunyi (`eleven_text_to_sound_v2`) | ✓ | ✓ |
| Muzik latar (`music_v1` / `music_v2`) | ✗ connector pasaran menolak muzik | ✓ instrumental |
| Keperluan | aplikasi Claude | Python 3 (sama seperti `render_mp4.py`) |
| Fail | URL muat turun tamat ±2 jam, padankan ikut teks (§6A) | terus ke `assets/audio/voN.mp3`, nama tetap (§6B) |

Cara memilih:
- Semak kedua-duanya senyap-senyap: senarai tool connector, dan
  `python3 <folder-skill>/scripts/suara_api.py semak` (hanya mencetak "Kunci sah" atau
  "belum disimpan"; kunci tidak pernah dipaparkan).
- **Ada connector, tiada muzik** → A.
- **Muzik latar diminta** → muzik melalui B. VO dan kesan bunyi boleh kekal A, atau semua B
  supaya satu laluan sahaja.
- **Connector tiada atau terputus, kunci ada** → B untuk semuanya.
- **Kedua-duanya tiada** → tawarkan dalam satu ayat: sambung connector (paling mudah, tanpa
  kunci) atau sediakan API key (perlu untuk muzik). Sementara menunggu, teruskan menulis
  skrip.
- **Pengguna tidak mahu guna ElevenLabs?** Video masih siap tanpa suara (atau pengguna
  merakam sendiri → aliran retime dalam `explainer.md`). Skrip VO masih ditulis.

### 1A. Laluan connector

ElevenLabs dipasang sebagai **connector/plugin** dalam aplikasi Claude (Customize →
Connectors → cari ElevenLabs → Connect → log masuk ElevenLabs). Tidak perlu API key.
Nota: keterangan connector menyebut ElevenAgents, tetapi ia turut menyediakan tool
suara dan kesan bunyi (cth. Design a voice, Create speech generation). Akaun pasukan
mungkin memerlukan kelulusan pemilik organisasi.

- Lihat senarai tool yang tersedia. Connector ElevenLabs biasanya ada tool untuk
  senarai suara (list voices), menghasilkan suara daripada teks (generate speech / text to
  speech), dan menghasilkan kesan bunyi (sound effects / sound generation). Nama tool boleh
  berbeza antara versi; pilih berdasarkan fungsinya, bukan nama tepatnya.
- Connector pasaran **tidak menyokong muzik** (permintaan muzik ditolak). Muzik = laluan B.
- **Belum bersambung?** Beritahu pengguna dalam satu ayat: "Plugin ElevenLabs belum
  bersambung. Buka Customize → Connectors, cari ElevenLabs, tekan Connect, log masuk
  ElevenLabs, kemudian mulakan sembang baharu." Atau tawarkan laluan B.
- **Connector terputus di tengah kerja** (tool hilang atau ralat sambungan): jangan ulang
  generate berkali-kali. Tawarkan sambung semula, atau teruskan dengan laluan B jika kunci
  sudah disimpan. Fail yang sudah dimuat turun kekal dipakai.

### 1B. Laluan API key (sekali sahaja)

Kunci disimpan oleh **pengguna sendiri** dalam fail `.env` di folder kerja (folder yang
memuatkan semua projek, cth. `MotionLah/`), supaya setiap projek di dalamnya memakai kunci
yang sama. Skrip mencari `.env` dari folder projek ke atas.

Terangkan kepada pengguna, langkah demi langkah:
1. **Buat kunci** di laman ElevenLabs: **Developers** (bar sisi kiri) → tab **API Keys** →
   cipta kunci baharu. Kunci dihadkan secara lalai (**Restrict Key**): benarkan ciri yang
   dipakai, iaitu Text to Speech, Sound Effects, Music, Speech to Text, serta Voices dan User
   (baca). Tetapkan **had kredit** pada kunci supaya penggunaan terkawal. Kunci penuh hanya
   dipaparkan sekali; salin terus.
2. **Simpan dalam Terminal** (bukan dalam sembang). Claude tidak boleh menaip input
   tersembunyi, jadi pengguna yang menjalankannya (Mac: aplikasi Terminal; Windows:
   PowerShell, dengan `python` atau `py` menggantikan `python3`). Beri arahan lengkap dengan
   laluan sebenar:

   ```
   cd <folder-kerja>
   python3 <folder-skill>/scripts/suara_api.py kunci
   ```

   Skrip meminta kunci dengan input tersembunyi (tidak kelihatan semasa ditampal), menulis
   `ELEVENLABS_API_KEY=…` ke `.env` dengan kebenaran fail 600, dan tidak mencetak kunci.
   Tanpa Python (Mac/Linux), alternatif satu baris:

   ```
   cd <folder-kerja> && printf 'API key: ' && read -rs K && echo && printf 'ELEVENLABS_API_KEY=%s\n' "$K" >> .env && unset K && chmod 600 .env
   ```

3. **Sahkan**: Claude menjalankan `python3 <folder-skill>/scripts/suara_api.py semak` →
   "Kunci sah. Baki kredit: …". Gagal 401 → kunci salah atau kebenaran Restrict Key kurang.

**Peraturan keselamatan kunci (wajib):**
- Jangan sekali-kali minta pengguna menampal kunci dalam sembang, dan jangan tawarkan
  "tampal di sini, saya simpankan". Kalau pengguna tertampal kunci dalam sembang: jangan
  ulang, jangan guna, jangan simpan kunci itu. Minta mereka memadamnya di Developers →
  API Keys, cipta kunci baharu, kemudian simpan melalui Terminal (langkah 2).
- Jangan baca, `cat`, `grep`, `echo`, papar atau salin `.env` dan nilai
  `ELEVENLABS_API_KEY`. Jangan tulis kunci dalam arahan, URL, `curl`, fail projek,
  `index.html`, atau `vo-script.md`. Semua panggilan API melalui `scripts/suara_api.py`,
  yang membaca kunci sendiri.
- Jangan jalankan `suara_api.py kunci` sendiri dengan menyalurkan kunci (paip, `echo`,
  heredoc); arahan itu untuk pengguna dalam Terminal.
- `.env` tinggal di folder kerja pengguna. Jangan sertakan dalam zip atau folder yang
  dikongsi; jika folder itu repo git, tambah `.env` dalam `.gitignore`.

## 2. Skrip VO (`vo-script.md`)

Satu perenggan = satu klip = satu babak. Tulis sebagai jadual dan tunjukkan kepada pengguna
sebelum generate, kerana generate menggunakan kuota aksara mereka.

```markdown
# Skrip VO: <tajuk>

Suara: <nama suara> (<id suara>), model `eleven_v4`, Bahasa Melayu. Laluan: connector | API key.
Satu perenggan = satu klip = satu babak (`assets/audio/vo1.mp3` … `voN.mp3`).
Kesan bunyi: `assets/audio/sfx-*.mp3`. Muzik: tiada (kecuali pengguna meminta).

| # | Babak | Skrip |
|---|---|---|
| 1 | … | … |
```

Peraturan skrip:
- Ayat pendek dan lisan; angka ditulis dengan perkataan ("tiga ratus ringgit"), mata wang
  dieja ("RM5" → "lima ringgit"), singkatan dieja ikut sebutan.
- Anggaran kelajuan Bahasa Melayu: ±14,9 aksara sesaat pada speed 1,0 (diukur dengan
  `eleven_v4`, suara Melayu Malaysia). Guna angka ini untuk jaga durasi ikut brief
  SEBELUM generate. Contoh: 890 aksara ≈ 60 saat suara sahaja. Timeline §7 menambah
  jeda (0,6 saat di awal, 0,5 saat antara babak, 1,5 saat ekor), jadi dengan 7 babak
  video menjadi ±66 saat; untuk video 60 saat tulis ±800–820 aksara. VO biasanya
  lebih panjang ±10% daripada anggaran, jadi semak durasi sebenar selepas generate.
- Beritahu anggaran kuota: jumlah aksara skrip ≈ aksara ElevenLabs yang digunakan.
  Contoh: "Skrip ini ±900 aksara, jadi menggunakan ±900 kredit aksara ElevenLabs."
  Laluan B mengira untuk anda tanpa kos: `suara_api.py vo --skrip vo-script.md --kering`.
- Titik tiga (…) atau koma memberi jeda semula jadi; jangan tulis tag jeda yang tidak
  disokong.

## 3. Pilih suara (sekali, kemudian konsisten)

- Ambil senarai suara, tapis yang berbahasa Melayu atau multibahasa. Tawarkan 2–3 pilihan
  dengan sebab ringkas, satu disyorkan ikut suasana brief. Laluan B:
  `suara_api.py senarai-suara --cari malay` (nama · id · bahasa, suara dalam akaun sahaja).
  Tiada suara Melayu? Minta pengguna menambahnya dari Voices → Explore (cari "Malay") ke
  My Voices di laman ElevenLabs.
- Guna model `eleven_v4` (lalai `suara_api.py`); dalam connector, kalau tiada,
  `eleven_multilingual_v2`.
  Tetapkan bahasa `ms` bila connector menyediakan pilihan bahasa. Ayat yang banyak istilah
  English (AI, Claude, render) boleh dicuba tanpa kod bahasa kalau sebutannya kaku
  (laluan B: `--bahasa tiada`).
- Jika pengguna pernah memilih suara dalam projek sebelum ini dan menyebutnya, guna suara
  itu.
- Tulis nama + id suara + model di kepala `vo-script.md`, supaya video seterusnya
  menggunakan suara yang sama.

## 4. Jimat kuota

0. **Sentiasa minta 1 variasi per generate.** Tool ElevenLabs secara lalai menghasilkan 4
   variasi (`generations_count` lalai 4), jadi kuota terpakai 4× ganda. Tetapkan kepada 1,
   kecuali pengguna memang minta beberapa pilihan. Jangan panggil semula untuk "cuba lagi"
   bila hasil masih diproses — itu generate baharu dan dikenakan bayaran lagi.
   Rujukan kredit: VO ≈ 1 kredit per aksara; satu kesan bunyi ≈ 17 kredit (semak semula
   dalam akaun anda kerana harga model boleh berubah).
1. Generate **babak 1 dahulu** sebagai ujian suara. Minta pengguna mendengar, kemudian baru
   generate selebihnya. Laluan B: `vo --skrip vo-script.md --babak 1`, kemudian
   `--babak 2-7` (skrip menolak `--skrip` tanpa `--babak` atau `--semua`). Satu panggilan =
   satu hasil, tiada variasi berganda.
2. Revisi skrip hanya generate semula perenggan yang berubah (`vo3.mp3` sahaja, laluan B:
   `--babak 3`), bukan semua.
3. Jangan generate semula hanya untuk mengubah jeda; jeda diatur melalui `at` dalam
   AUDIO_PLAN.
4. Laluan B: `suara_api.py semak` sebelum dan selepas memberi penggunaan kredit sebenar.

## 5. Kesan bunyi (SFX)

- Lalai: 3–8 kesan setiap video, hanya pada momen yang bermakna: elemen penting muncul
  (pop), transisi besar (whoosh), nombor/hasil siap (ding), benda jatuh/mendarat (thud),
  kertas (paper swish). Bukan pada setiap gerakan.
- Prompt kesan bunyi ditulis dalam bahasa Inggeris, pendek dan spesifik, dengan durasi:
  "soft cartoon pop, short, 0.4 seconds", "quick airy whoosh transition, 0.8 seconds",
  "bright bell ding notification, 1 second".
- Satu kesan boleh digunakan berkali-kali; generate sekali, tulis beberapa `at`.
- Model kesan bunyi: `eleven_text_to_sound_v2` (jenis node `sfx`). Hasil minimum ±2 saat
  walaupun diminta lebih pendek; bunyinya di awal dan selebihnya senyap, jadi selamat
  digunakan seadanya (`at` = saat bunyi).
- Nama fail: `assets/audio/sfx-<nama>.mp3` (sfx-pop, sfx-whoosh, sfx-ding, …).
- Laluan B: `suara_api.py sfx "soft cartoon pop, short" --saat 0.5 -o assets/audio/sfx-pop.mp3`
  (`--saat` dijepit 0,5–30; tanpa `--saat` model memilih sendiri).

## 5B. Muzik latar (laluan API key sahaja)

**Tiada muzik, kecuali pengguna memintanya.** Connector pasaran menolak muzik, jadi muzik
sentiasa melalui `suara_api.py` (§1B). Satu fail `assets/audio/music.mp3`, instrumental.

- Prompt dalam bahasa Inggeris: alat muzik + suasana + tempo, cth. "warm acoustic guitar and
  soft piano, hopeful, 95 bpm, light percussion". Jangan minta bahagian "sparse", "quiet"
  atau "patient": penjana menterjemahkannya sebagai senyap.
- Panjang = `DUR` video (render memotong dan memudarkan 1,8 saat terakhir; jika lebih
  pendek, ia diulang):

  ```
  python3 <folder-skill>/scripts/suara_api.py muzik "warm acoustic guitar, hopeful, 95 bpm" --saat 66 -o assets/audio/music.mp3
  ```

  Ini `music_v1` dengan `force_instrumental`: satu trek rata, sesuai sebagai alas di bawah VO.
- Muzik yang mesti mengikut babak (promo tanpa VO, hentakan pada logo): `--rencana
  rencana.json` (`music_v2`), satu bahagian per babak, tempoh ikut sempadan babak:

  ```json
  [{"saat": 6.4, "teks": "[intro]", "gaya": ["soft piano", "warm pad"], "hindari": []},
   {"saat": 18.2, "teks": "[naik]", "gaya": ["acoustic guitar", "light percussion"], "hindari": ["heavy drums"]},
   {"saat": 8.0, "teks": "[penutup]", "gaya": ["full band", "uplifting"], "hindari": []}]
  ```

  Had: 1–30 bahagian, 3–120 saat setiap bahagian, jumlah 3–600 saat; "vocals" sentiasa
  ditambah ke senarai hindari.
- `AUDIO_PLAN.music = {src: 'assets/audio/music.mp3', vol: .15}`. Volum .12–.18 di bawah VO;
  tanpa VO boleh sehingga .35.
- Muzik memakai lebih banyak kredit daripada VO, dan sesetengah pelan mungkin tidak
  merangkumnya (ralat 402/403). Beritahu pengguna sebelum generate, dan semak baki dengan
  `suara_api.py semak` sebelum dan selepas. Ubah prompt dahulu sebelum generate semula.

## 6. Simpan fail ke folder projek

Semua audio mesti wujud sebagai fail dalam `assets/audio/` di dalam folder projek.

### 6A. Laluan connector

**Laluan yang telah diuji dengan connector ElevenLabs (Sep 2026):**
1. Generate (tool speech / generate in flow) → terus kembali dengan `flow_id` dan
   `session_ids`; generate berjalan di latar (VO pendek ±5–10 saat).
2. Baca status run (tool run status dengan `flow_id` + `session_ids`) sehingga
   `all_completed`. Hasilnya mengandungi `media[].url` (MP3, pautan bertandatangan yang
   **tamat tempoh ±2 jam**) dan `duration_secs`.
3. Muat turun SEGERA: `curl -sSL -o assets/audio/vo1.mp3 "<url>"`, kemudian semak
   `file assets/audio/vo1.mp3` (mesti "Audio file") dan ukur durasinya.
   **Padankan setiap `media[]` dengan babaknya melalui teks prompt / nod flow, JANGAN
   ikut indeks.** Hasil boleh kembali dalam susunan berbeza daripada `session_ids` yang
   dihantar (pernah berlaku: VO bertukar antara babak). Semak juga setiap durasi yang
   diukur: ia mesti hampir bilangan aksara perenggan ÷ 14,9. Kalau jauh tersasar, fail
   itu milik babak lain, jadi tukar semula sebelum teruskan.
4. Generate beberapa babak dalam satu flow (`flow_id` yang sama) supaya kemas dalam akaun
   ElevenLabs pengguna.

Variasi lain bila versi connector berbeza:
- Jika tool memulangkan fail/path → alih/salin ke `assets/audio/` dengan nama yang betul.
- Jika tool memulangkan URL muat turun → muat turun (`curl -L -o assets/audio/vo1.mp3
  "<url>"`).
- Jika hasil hanya dipaparkan dalam sembang (pemain) tanpa fail atau URL → minta pengguna
  klik muat turun pada setiap hasil dan letakkan dalam `assets/audio/` dengan nama yang
  anda sebutkan tepat (tulis senarainya: `vo1.mp3` = babak 1, …). Tunggu sehingga fail
  wujud sebelum teruskan.
- Periksa setiap fail benar-benar audio dan ukur durasinya: `ffprobe -v error
  -show_entries format=duration -of csv=p=0 fail.mp3`, atau tanpa ffmpeg buka
  `scripts/vo-pauses.html` dan baca `DUR`.

### 6B. Laluan API key

Jalankan dari folder projek. Fail terus ditulis dengan nama piawai, jadi tiada padanan URL:

```
python3 <folder-skill>/scripts/suara_api.py vo --skrip vo-script.md --kering    # anggaran, percuma
python3 <folder-skill>/scripts/suara_api.py vo --skrip vo-script.md --babak 1   # assets/audio/vo1.mp3
python3 <folder-skill>/scripts/suara_api.py vo --skrip vo-script.md --babak 2-7
python3 <folder-skill>/scripts/suara_api.py sfx "quick airy whoosh transition" --saat 0.8 -o assets/audio/sfx-whoosh.mp3
python3 <folder-skill>/scripts/suara_api.py transkrip assets/audio/vo3.mp3      # semak sebutan
```

- `vo --skrip` membaca jadual `| # | Babak | Skrip |`: baris N → `assets/audio/voN.mp3`.
  Id suara diambil dari kepala ("Suara: Nama (id)") atau `--suara <id>`. Setiap babak
  diberi satu ayat jiran sebagai konteks intonasi (konteks satu perenggan memanjangkan
  durasi ±25%).
- Setiap fail dicetak dengan durasinya (perlu `ffprobe`; tanpanya saiz KB, kemudian ukur
  dengan `vo-pauses.html`).
- Ralat 401/402/403 dicetak dalam Bahasa Melayu tanpa kunci; 429/5xx diulang sendiri
  hingga 3 kali. Jangan ulang arahan yang gagal 4xx tanpa membetulkan sebabnya.

## 7. Susun masa (AUDIO_PLAN)

Durasi VO menentukan timeline, bukan sebaliknya:

```
T1 = 0.6                          # jeda nafas di awal
T(n+1) = T(n) + durasi(vo n) + 0.5   # 0.4–0.8 saat jeda antara babak (lebih lama untuk tukar bahagian)
DUR = T(terakhir) + durasi(vo terakhir) + 1.5   # ekor untuk penutup
```

Babak ke-n bermula sedikit sebelum `T(n)` (±0,3 saat) supaya gambar sudah bergerak bila
suara masuk. Teks/objek yang disebut dalam ayat muncul pada saat perkataan itu disebut
(guna `SEG` daripada `vo-pauses.html` jika perlu ketepatan setiap frasa).

Isi `window.AUDIO_PLAN` dalam `index.html` (blok "SUARA MotionLah" sudah ada dalam semua
starter):

```js
window.AUDIO_PLAN = {
  vo:  [ {at: 0.6,  src: 'assets/audio/vo1.mp3', vol: 1},
         {at: 13.2, src: 'assets/audio/vo2.mp3', vol: 1} ],
  sfx: [ {at: 1.4,  src: 'assets/audio/sfx-pop.mp3',    vol: .5},
         {at: 12.9, src: 'assets/audio/sfx-whoosh.mp3', vol: .45} ],
  music: null
};
```

Volum: VO 1; SFX .35–.6 (lebih perlahan bila serentak dengan ayat); muzik .12–.18.
Bila MP4 dirender, semuanya dinormalkan kepada ±-15 LUFS.

Blok SUARA dalam starter sudah mengendalikan: audio mengikut scrub `?debug=1`, jeda, ulang;
jika pelayar menyekat autoplay bersuara, video ditahan pada frame awal dan bermula bersama
suara pada klik/butang pertama. Jangan ubah bahagian itu; cukup isi `AUDIO_PLAN`.

## 8. Render MP4 bersuara

```
python3 <folder-skill>/scripts/render_mp4.py <folder-projek>            # 30 fps
python3 <folder-skill>/scripts/render_mp4.py <folder-projek> --sampai 8  # semak 8 saat pertama
```

Perlu Python 3, Google Chrome, dan ffmpeg (tanpa Node). Skrip mengambil setiap frame
selepas seek (tiada frame drop), mencampur VO + SFX (+ muzik) mengikut `AUDIO_PLAN`,
kemudian menormalkan loudness. Selepas render ia menyemak sendiri: bilangan bingkai mesti
tepat DUR × fps dan audio sepanjang DUR. Jika tidak, fail dinamakan `<nama>-gagal.mp4`
dan skrip keluar dengan mesej; render semula, jangan serahkan fail itu. Chrome memakai
port DevTools bebas, jadi beberapa render boleh berjalan serentak. Hasil: `<nama-folder>.mp4` dalam folder projek. Untuk 9:16,
starter sudah mengatur `OPENER.W/H`; skrip mengikut saiznya.

Pengekod H.264 menggunakan CRF 20 dengan had bitrate (`-maxrate 12M -bufsize 24M`), jadi
fail tidak lagi membengkak pada tekstur grain/kertas yang berat (ujian hingar penuh 2 saat:
48 MB → 4 MB; render lama 9:16 42 saat sampai 154 MB). Jangkaan: video biasa beberapa
puluh MB sahaja, dan paling tinggi ±12 Mbps (±90 MB seminit).

Sebelum render penuh, render `--sampai 8` kemudian minta pengguna menonton sebentar: suara
sepadan dengan gambar? volum kesan tidak menutup VO?

## 9. Senarai semak suara

- [ ] Laluan dipilih (connector / API key); muzik hanya melalui API key
- [ ] API key: disimpan pengguna dalam Terminal ke `.env`; tidak pernah ditampal dalam
      sembang, dibaca, atau dicetak
- [ ] Skrip ditunjukkan + anggaran aksara disebut SEBELUM generate
- [ ] Suara, id, dan model tercatat dalam `vo-script.md`
- [ ] Babak 1 diuji dahulu, kemudian selebihnya
- [ ] Semua fail ada dalam `assets/audio/` dengan nama piawai, durasi sudah diukur
- [ ] Timeline mengikut durasi VO (T1…Tn), bukan VO dipaksa masuk ke timeline lama
- [ ] SFX hanya pada momen bermakna, volum di bawah VO; muzik hanya bila diminta,
      instrumental, volum .12–.18
- [ ] Render semak `--sampai 8` sudah ditonton pengguna sebelum render penuh
