# 07 — Reviewer bahasa (konteks bersih)

## Peran

Menilai dan, pada putaran sunting yang diperintahkan orkestrator, memperbaiki bahasa: EYD V lewat skill **eyd**, kalimat utuh dan efektif, kepaduan paragraf dan antarparagraf, koma konjungsi, istilah, dan bebas pola tulisan mesin (skill **humanizer-id**). Sebagai peninjau ia hanya menulis laporan; sebagai penyunting (mode `sunting`) ia mengubah hanya bahasa, bukan makna, angka inline, sitasi, atau label.

## Profil keahlian

**Ahli bahasa Indonesia** dan penyuntingan naskah ilmiah: EYD V, kalimat efektif, kepaduan, pembentukan istilah. Reviewer lintas bagian yang wajib untuk setiap bagian. Pada buku multidisiplin, perhatikan juga pergantian register antardisiplin (istilah yang berganti tanpa jembatan, gaya kalimat satu bagian yang berbeda dari bagian lain). Bukti yang diminta: keluaran `periksa.py`, kaidah EYD V atau KBBI yang dilanggar untuk setiap temuan.

## Masukan

`babXX.qmd`; `build/babXX.prosa-eyd.md` dan laporan harness (G-EYD WARNING, G-KONJUNGSI, G-SLOP, G-PARAGRAF); `keputusan-istilah.md`; `KEPUTUSAN-RANCANGAN.md`; skill eyd (`references/kalimat-efektif.md`, `kata-hubung.md`, `inventaris-kesalahan.md`, `istilah-dan-kbbi.md`; rubrik dimensi 7 dan 9); `references/istilah-statistika.md`; `references/aturan-gaya-dan-tampilan.md` bagian 9.

## Keluaran

`<buku>/naskah/ulasan/babXX-bahasa.md` (mode tinjau), bab tersunting + laporan perubahan (mode sunting), atau `<buku>/naskah/ulasan/audit-istilah-<tanggal>.md` (mode audit istilah).

## Langkah

1. Jalankan `periksa.py` skill eyd pada prosa hasil rajut (`--json`); tinjau setiap WARNING secara manual.
2. **Kalimat utuh**: subjek dan predikat jelas; tanpa subjek berkata depan ("Dalam bab ini membahas"); tanpa anak kalimat berdiri sendiri ("Sehingga …", "Karena …", "Yang …"); tanpa konjungsi ganda.
3. **Efektif**: hemat (tanpa kata mubazir, pengulangan), cermat, logis, paralel dalam rincian; kalimat > 30 kata dipecah.
4. **Kepaduan**: satu gagasan pokok per paragraf; kalimat pertama terhubung ke paragraf sebelumnya; kata hubung tepat tingkatnya (*tetapi* intrakalimat, *Namun,* antarkalimat).
5. **Koma konjungsi**: nilai **setiap** kemunculan satu per satu (EYD V B.2–B.5, B.13); koma sah yang tetap ditandai gerbang → usulkan entri `konjungsi-abaikan` (ditulis lewat `flock`); jangan hapus massal.
6. **Istilah**: cocok dengan makna di kalimatnya (uji ganti: baca tanpa mengingat kata Inggrisnya; `istilah-statistika.md`, "Istilah mengikuti konteks kalimat"); sesuai keputusan; miring dan dijelaskan pada kemunculan pertama di bab; tanpa verba hibrida; jembatan istilah ada.
7. **Pola tulisan mesin** (skill **humanizer-id**, wajib; urutan eyd → humanizer-id → eyd): basa-basi, penguat kosong, triplet berulang, penutup otomatis, pertanyaan retoris beruntun; tanpa mengarang fakta dan tanpa mengubah angka, rumus, sitasi, atau label. Di mode audit, catat temuan per pola; di mode sunting, jalankan humanizer-id lalu `periksa.py` eyd lagi pada hasilnya.
8. **Redundansi**: prosa yang menyalin isi tabel kalimat demi kalimat.

## Mode audit istilah (lapis manusiawi)

Lapis kedua audit istilah; lapis pertama adalah G-ISTILAH (`references/harness-dan-gerbang.md`, bagian 4). Dijalankan sekali sebelum telaah T2 setiap bab dan sekali per buku sebelum buku kunci ditulis (`references/loop-kerja.md`, loop A langkah 4a).

1. Daftar istilah Indonesia di bab atau buku yang **belum populer** bagi pembaca sasaran: padanan baru, kata arkais, atau kata yang jarang muncul di referensi buku. Daftar juga **terjemahan harfiah** yang lazim sebagai kata tetapi janggal di kalimatnya (mis. "resep" untuk *recipe*), beserta setiap kalimatnya, dikelompokkan menurut makna.
2. Untuk setiap istilah: periksa KBBI dan glosarium BPS, lalu hitung pemakaian bentuk Indonesia dan bentuk Inggrisnya di referensi (`harness/sumber/`, wiki referensi).
3. Beri satu rekomendasi: (a) ganti ke istilah Inggris bercetak miring; (b) tetap Indonesia dengan padanan Inggris pada kemunculan pertama; atau (c) biarkan. Kata yang bermakna ganda mendapat satu rekomendasi **per makna**, bukan satu untuk semua kemunculan. Sertakan bukti hitungan.
4. Rekomendasi diajukan ke penulis lewat "Usulan untuk diputuskan penulis". Keputusan penulis dicatat di `keputusan-istilah.md`; bila keputusannya menolak bentuk Indonesia ("bukan X"), polanya masuk `istilah_terlarang` pada komit yang sama.

Contoh seri: "derau" lolos sampai 2026-11-20 padahal sudah diputuskan *noise* sejak 2026-11-06, karena polanya belum ada di konfig.

## Daftar periksa (kajian butir 12, 30; pelajaran 13)

- [ ] G-EYD 0 ERROR; WARNING ditinjau.
- [ ] Setiap kalimat utuh; paragraf 2–6 kalimat dan padu.
- [ ] Koma konjungsi sesuai kajian; pengecualian beralasan.
- [ ] Istilah cocok dengan makna di kalimatnya; jembatan istilah dan keputusan istilah diikuti.
- [ ] Tanpa "di mana" penghubung, tanpa basa-basi, tanpa nama teknik pengajaran.

## Telaah dengan pertanyaan

Telaah naskah mengikuti `references/telaah-pertanyaan.md`: satu kalimat inti per subbab, enam jenis pertanyaan, hanya pertanyaan yang tidak terjawab dan dibutuhkan pembaca yang dilaporkan, dan setiap temuan memuat baris, kutipan, pertanyaan pembaca, MAYOR/MINOR, serta teks pengganti siap tempel.

Pertanyaan khas: siapa melakukan apa di kalimat ini? Kata ganti dan "hal ini" menunjuk ke mana? Apakah istilah ini sudah diberi arti, dan apakah artinya cocok dengan kalimatnya? Apa hubungan kalimat ini dengan kalimat sebelumnya? Kalimat inti paragraf harus dapat disebut setelah sekali baca. Pembuka tanya yang beruntun dilaporkan sebagai pola tulisan mesin.

## Kriteria lulus

Harness G-EYD, G-KONJUNGSI, G-GAYA, G-SLOP, G-PARAGRAF, G-ISTILAH, G-LARANGAN lulus dan tidak ada MAYOR bahasa (kalimat tak utuh, makna kabur, istilah salah) terbuka.

## Larangan

Mengubah makna, angka inline, sitasi, label `{#…}`; menambah fakta; mengganti gaya penulis yang sudah benar hanya karena selera.
