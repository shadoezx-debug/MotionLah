# Anti-PPT — hukum reka bentuk babak

Dokumen ini ialah sebab skill ini wujud: hasil yang "secara teknikal betul" tetap
gagal jika terasa seperti persembahan PPT.

## Kenapa model sentiasa jatuh ke corak slide

Model dilatih menyusun MAKLUMAT: tajuk → penerang → bukti sokongan.
Struktur itu bagus untuk dokumen, dan fatal untuk motion graphic.
Video promosi tidak menerangkan — ia **menyatakan**, satu pukulan per shot,
dan membiarkan gerakan + muzik membawa emosinya. Jika anda rasa
sesebuah babak "kurang maklumat", itu justeru tanda babaknya sudah betul.

## Jadual pelanggaran → pembetulan

| Pelanggaran | Pembetulan |
|---|---|
| Kicker "02 — CIRI" + tajuk 2 baris + body copy 2 baris + 4 chip badge, layout lajur kiri-kanan | Satu ayat ≤ 5 patah perkataan di tengah-atas + satu objek produk naik ke tengah |
| Tiga baris teks besar berisi tiga dakwaan "TANPA …" | Headline 2 perkataan + satu cara daripada menu ciri (`opener-konsep.md`): satu ciri didemo, perkataan bertukar, objek bertransformasi, kad dikocok, grid tile… — dipilih per projek |
| Opener produk B memakai kulit opener produk A (palet, glow, nebula, font yang sama) kerana diambil daripada starter/projek lama | Gaya diturunkan daripada jenama B melalui style brief: palet daripada logo/ikon B, font berkarakter lain, bahasa latar lain, tanda tangan gerak lain (SKILL.md Hukum #3) |
| Semua tajuk HURUF BESAR SEMUA, font lebar berat 800, sentiasa di tengah, masuk dengan stagger huruf yang sama — terasa kaku | Sentence case berat 500, penekanan pada kata kunci (sorotan perkataan pilihan — boleh juga perkataan demi perkataan, saiz, jeda, objek di sebelah perkataan), tanpa noktah automatik (tanda baca hanya jika mengubah makna), saiz/arah/posisi berselang-seli (techniques.md §1) |
| Setiap tajuk/dakwaan diakhiri noktah, termasuk frasa dua perkataan — terasa kaku dan seperti template | Default tanpa noktah; `?` untuk soalan sebenar, noktah hanya untuk gaya dua ayat pendek yang disengajakan dan konsisten (techniques.md §1 peraturan 5) |
| Ladang 96 batang cahaya putih ber-bloom di belakang tajuk — latar sesak, teks tidak kontras | Poket gelap di bawah teks, zarah berwarna sisi gelap palet dan malap, ≤ 40 elemen terang, bloom hanya pada objek (techniques.md §1b) |
| Semua opener gelap dengan nebula/zarah, latar tidak pernah dipertimbangkan per segmen | Latar daripada tema (gradien cerah, warna lembut, blok warna, kertas, foto, atau gelap); pertukaran diputuskan per segmen dalam style brief dan berlaku di sebalik cut/wipe (techniques.md §7b) |
| Setiap opener memberi perkataan sorotan (garis bawah/pill) pada setiap ayat, atau memakai pill + bintang yang sama persis dengan projek lain | Sorotan perkataan pilihan dan diputuskan dalam style brief; jika dipakai, satu bentuk per video yang dipilih per projek, bukan pada setiap ayat, ornamen hanya daripada bentuk jenama (techniques.md §1) |
| Opener app/SaaS hanya memaparkan screenshot pegun yang di-zoom atau digeser | UI dibina semula daripada komponen produk, digunakan (kursor, jari, atau UI yang bertindak balas sendiri), data mengisi, transisi dibawa UI (`opener-konsep.md` bahagian animasi UI) |
| Video ditampal skrin penuh dengan `autoplay loop`, berjalan dengan jamnya sendiri, dan animasi lain berhenti sepanjang klip dimainkan | Klip dipasang melalui `clip()` sebagai layer footage yang terikat pada timeline, dibungkus bekas/peranti/bingkai yang turut dianimasikan, teks dan anotasi tetap hidup di atasnya (techniques.md §9b) |
| Dua opener untuk produk berbeza sama-sama berlatar batang/kepingan cahaya meluncur ke tepi ("lane" / "range") — hasil peraturan "objek melintas setiap saat" | Gerak latar dipilih daripada menu techniques.md §7c (gradien berpindah, blob, grain hidup, sapuan cahaya, bentuk berputar, zarah naik, grid bernafas…) dan berbeza daripada projek sebelumnya; aliran mendatar hanya untuk tema kelajuan/aliran |
| Transisi: blok/segi empat warna rata gergasi menyapu serong pada setiap cut ("kotak segi empat pelik"), atau garis nipis menyapu | Menu transisi techniques.md §4c: push-through 3D, kad berputar dari kedalaman, objek bertebal melepasi lensa, mask bentuk jenama, sapuan cahaya; minimum dua jenis, satu berkedalaman, wipe ≤ 2 |
| Latar flat satu warna (gelap atau cerah) dari awal hingga akhir | Permukaan latar ≥ 2 lapisan daripada menu §7d: glow horizon, duotone pepenjuru, mesh blob, spotlight + tint, langit berlapis, tekstur — warna daripada palet |
| Latar pegun, atau warna latar tidak pernah bertukar walaupun segmen/tenaga berubah | Latar sentiasa bergerak (§7c); warna latar boleh bertukar bila-bila masa diperlukan asalkan ada pencetus yang kelihatan: benda menutup lensa, aksi UI, push ke satah warna, medan menyapu, cut pada ketukan (techniques.md §7b) |
| Menyalin palet, font dan susun atur video rujukan yang dihulurkan pengguna | Ambil rentak dan tenaganya sahaja; kulit lahir daripada tema produk — beritahu pengguna dalam satu ayat |
| Memaparkan `com.example.app` (nama package) pada babak CTA | Dibuang. Pengguna tidak peduli; jika perlu, cukup baris hasil carian store |
| Teks masuk/keluar dengan kamera statik | Saiz shot bertukar ke elemen yang sedang bercerita (techniques.md §3b) + koreografi elemen bertindih (§4b); kamera bernafas sebagai lapisan asas; push-through hanya jika bermotivasi, ±1 per video |
| "Zoom in-out" dilakukan sebagai kamera bernafas beberapa peratus — tidak kelihatan, video tetap terasa statik | Pertukaran saiz shot yang jelas: kamera mendekati elemen (medium close-up / close-up) kemudian berundur ke wide apabila komposisi memerlukan seluruh frame; label pada lapisan skrin supaya tidak terpotong (techniques.md §3b) |
| Glow tebal 4 lapis pada semua tajuk | Tajuk putih bersih + drop shadow nipis; glow disimpan untuk OBJEK (objek produk, ornamen) |
| Latar warp 520 garis putih panjang | 300 zarah pendek berwarna gelap senada — latar tidak boleh bersaing dengan subjek |
| Latar biru sekata (flat) | Gradasi menegak tegas: hampir hitam di atas, menyala di horizon bawah |
| Elemen UI (badge status) muncul mendahului ayat utamanya | Urutan perhatian: ayat → objek utama → butiran sokongan |
| Zoom push-through dipakai pada SEMUA transisi | Perpustakaan gerakan: spin, yaw 3D, roll, elemen terbang melepasi lensa; zoom hanya apabila bermotivasi (cth. menyelam ke skrin mockup). "Satu jenis transisi pada semua cut" = template transisi PPT, cuma versi mahal |
| Whip-pan translasi — tepi stage tersingkap jadi gap hitam | Terbaca "tukar halaman". Jangan sekali-kali menganjak dunia sampai tepinya kelihatan |
| Spin/yaw/roll kejut (zoom+putar mengejut dengan blur pada setiap cut) | Itu bahasa PRESET editor video, bukan motion design. Gantikan: kamera bernafas + koreografi elemen bertindih + object wipe |
| Demo UI terasa statik: UI penuh dalam frame, kamera diam, hanya kursor bergerak, klik terlalu kecil untuk dibaca | Kamera mengikut interaksi jika perlu: dekati kawasan yang akan diklik (scale 1,4–2,2, 0,6–0,9 saat ease in-out), klik terbaca, kemudian berundur/anjak ke hasilnya; bukan pada setiap klik (techniques.md §8) |
| Opener produk berlainan keluar dengan rangka sama: teks zoom kemudian keluar ke kiri, tiga tile ciri, kotak input ditaip, hook → ciri → ciri → janji → logo → CTA — kesannya template walaupun warnanya baharu | Tiga calon konsep daripada `opener-konsep.md`, satu dipilih berdasarkan sifat produk; cap jari struktur berbeza daripada opener sebelumnya; komponen kanonik maksimum dua dan hanya jika dituntut konsep |

## Corak gagal yang lazim pada explainer

Contoh explainer sejarah 30 saat, 6 babak, yang terasa seperti PPT. Kodnya:

| Yang dibuat | Kenapa PPT | Yang sepatutnya |
|---|---|---|
| 6 × `<section class="scene">` berisi foto full-bleed, dinyalakan `autoAlpha` bergilir | Tukar section = tukar slide, apa pun transisinya | Satu dunia yang mengalir; babak bertukar kerana kamera/dunia bergerak atau whip ke sudut lain |
| Setiap section: eyebrow (kicker) + tajuk 2 baris + kredit | Tiga tingkat teks = layout slide | Satu nombor/ayat besar + satu label yang hidup dalam dunia |
| Gerak hanya Ken Burns foto 1.08 → 1.015 dan scale bump `#world` 1.12 → .96 pada setiap cut | Gerak yang sama pada semua cut = template | Parallax, objek melintas, whip, instrumen (peta/profil/speedometer), kamera bernafas berbeza per momen |
| Light leak pada setiap cut | Preset editor video | Simpan untuk satu momen istimewa |
| Tiada subjek yang bertahan antara babak | Tiada apa yang "dibawa" penonton | Hero hadir > 60 % tempoh |

Pelajaran: hukum naratif sahaja tidak cukup; perlu larangan struktur yang boleh disemak daripada kod
(SKILL.md → "Larangan struktur") dan starter yang memaksa rig yang betul
(`assets/starter-explainer.html`).

## Prinsip yang boleh dibawa ke projek mana pun

1. **Satu shot = satu pernyataan.** Ayat ≤ 5 patah perkataan lebih kuat daripada
   ayat lengkap. "Dua perkataan. Satu pukulan." mengalahkan "Aplikasi ini
   boleh buat X, Y, dan Z untuk anda".
2. **Hierarki perhatian per babak:** ayat dahulu, objek utama menyusul,
   butiran paling akhir — jangan sekali-kali terbalik.
3. **Teks panjang ialah bug.** Jika sesuatu dakwaan memerlukan > 6 patah perkataan,
   pecahkan jadi dua babak atau ubah jadi visual (ikon, nombor, mockup).
4. **Metadata bukan kandungan.** Nama package, URL panjang, versi, footnote —
   buang. Penonton awam tidak membacanya, penonton teknikal tidak memerlukannya.
5. **Mockup UI ialah pengecualian teks banyak** — skrin aplikasi boleh penuh
   teks kecil kerana ia dibaca sebagai IMEJ, bukan sebagai teks. Justeru
   itu: mockup mesti setia pada aplikasi asal (font, warna, layout).
6. **Gerakan ialah ayatnya juga.** Zoom masuk = penekanan; pan menyusur =
   pendedahan berperingkat; pull-back = reveal; bounce kecil = playful.
   Pilih gerakan yang semakna dengan ayatnya, jangan rawak.
7. **Transisi gaya motion designer, bukan preset editor.** Dua kegagalan
   lazim: whip translasi menyingkap tepi ("tukar halaman"); spin/yaw kejut
   terbaca sebagai kesan preset editor. Yang betul:
   (a) kamera BERNAFAS — drift zoom perlahan tanpa henti, tidak pernah
   menyentak; (b) perpindahan dilakukan KOREOGRAFI ELEMEN yang keluar-
   masuk bertindih masa; (c) OBJECT WIPE — sebuah elemen/ornamen menyapu
   dekat lensa menutup frame, babak bertukar di belakangnya; (d) zoom pantas
   hanya apabila BERMOTIVASI (menyelam ke skrin mockup). Sebarang kesan kejut
   (zoom/putar mengejut + blur pada setiap cut) ialah tanda bahaya.
8. **Kamera ialah penyatu.** Sebaik sahaja anda ada rig kamera yang menggerakkan
   seluruh dunia, babak-babak terpisah terasa satu filem. Tanpa itu,
   sebanyak mana pun kemasan per babak, hasilnya tetap deck yang di-autoplay.
9. **Rentak masuk-keluar tak simetri.** Masuk perlahan-tegas (0.7–1.3 saat,
   `power4.out`), keluar pantas (0.35–0.55 saat, `power2.in`). Simetri
   terasa mekanikal.
10. **Pilih 1–2 momen istimewa.** Kesan paling mahal (pan 3D per perkataan, logo
   build-on) dipakai sekali-dua sahaja. Jika dipakai di semua tempat,
   ia berhenti terasa istimewa.
11. **Jika ragu, gelapkan latarnya dan besarkan teksnya.** Kontras ialah
    produksi termurah yang paling kerap dilupakan.

## Kalibrasi rasa (heuristik pantas)

Screenshot sebuah frame kemudian tanya:

- Bolehkah frame ini jadi slide korporat tanpa diubah? → gagal, rombak.
- Adakah mata saya tahu hendak memandang ke mana dalam 0,2 saat? → jika tidak,
  kurangkan elemen.
- Jika semua teks disembunyikan, adakah latarnya masih menarik tetapi tidak
  bingit? → kedua-duanya mesti ya.
- Adakah ada sesuatu yang BERGERAK kerana kamera, bukan kerana elemen
  menganimasikan dirinya sendiri? → mesti ya pada setiap transisi.
