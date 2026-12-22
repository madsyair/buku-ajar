---
name: buku-ajar
description: "Alur multi-agen untuk menulis, menyunting, mengulas, dan menerbitkan buku ajar atau diktat satu mata kuliah berbahasa Indonesia (EYD V) bidang statistika, sains data, dan komputasi dengan Quarto, R/Python, Stan/brms: pegangan mahasiswa dengan sapaan kita, latihan dan kunci jawaban berubrik, seri buku, buku multidisiplin, audit ilustrasi, tahap gaya, dan editor penerbitan. Menegakkan gerbang mutu yang dapat dieksekusi (angka dari kode, klaim berkutipan verbatim, rumus dan simbol, struktur bab, sitasi) dan loop tulis → harness → ulasan paralel → perbaikan → gaya → render. Gunakan bila pengguna membuat, melanjutkan, merevisi, atau mengaudit buku ajar, diktat, bab buku ajar, seri buku ajar, atau kunci jawaban, atau menyebut 'bab berikutnya', 'kerangka bab', 'ulasan pembaca', 'kunci jawaban', 'siap terbit'. Bukan untuk modul atau petunjuk praktikum per pertemuan (buku-praktikum), buku referensi atau monograf hasil penelitian (buku-referensi), atau satu subbab/penjelasan konsep saja (sokratik-feynman)."
---

# Buku ajar (multi-agen, harness, loop)

Skill ini menyarikan proses nyata penulisan seri buku statistika Bayesian (Choir, STIS, 2026: tiga buku induk, tiga buku kunci, ±1.200 klaim terverifikasi) menjadi alur yang dapat diulang. Tiga janji: **benar** (setiap angka dihitung kode, setiap klaim berkutipan verbatim dari sumber yang dibuka), **dipahami** (alur digerakkan pertanyaan pembaca dan diuji dengan penjelasan ulang oleh pembaca berlapis), dan **rapi dicetak** (gerbang tampilan sampai PDF dan Word).

## Kapan dipakai

- Buku/diktat/modul baru, satu bab baru, atau seri beberapa buku dengan pembagian topik.
- Putaran sunting setelah keputusan gaya penulis (judul, istilah, koma, atribusi) yang harus diterapkan ke semua buku.
- Audit buku jadi; buku kunci jawaban untuk pengajar; audit dan pembuatan ilustrasi; kemasan kode sumber.
- Permintaan kecil (satu paragraf, satu gambar): cukup terapkan `references/aturan-gaya-dan-tampilan.md`, jalankan kode, dan harness bab itu; tidak perlu agen penuh.

## Prinsip gaya yang tertanam

Label internal skill: gaya **bertanya** ("Sokratik") dan gaya **menjelaskan-ulang** ("Feynman"). **Kedua nama itu (dan "Socrates", "teknik Feynman") tidak pernah muncul di naskah buku**; gerbang G-LARANGAN menolaknya. Brief buku menulis gayanya dengan deskripsi, bukan nama.

1. Alur prosa digerakkan **pertanyaan wajar pembaca** yang dijawab subbab. Pertanyaan itu alat berpikir penulis dan peninjau: pembuka subbab **tidak harus** kalimat tanya (paling banyak sekitar sepertiga subbab isi, tidak dua berurutan; keputusan penulis 2026-12-16). Subjudul **bukan** kalimat tanya.
2. Setiap subbab harus dapat **dijelaskan ulang** pembaca sasaran dalam beberapa kalimat sederhana; penulis menulis penjelasan tanpa notasi sebelum rumus; pembaca uji mengujinya.
3. **Intuisi → rumus → interpretasi angka** dari kode buku sendiri, dengan satuan dan ketidakpastian. Rumus dan simbol mengikuti `references/rumus-dan-simbol.md`.
4. Contoh dari **pengetahuan umum dan konteks Indonesia**; analogi dipetakan dan diberi batas.
5. Istilah asing tanpa padanan lazim **dicetak miring dan dijelaskan** pada kemunculan pertama di setiap bab; satu istilah baru per kalimat; **jembatan istilah** antarbab/antarbuku. **Padanan mengikuti konteks kalimat**: dipilih menurut makna dan bidang kalimatnya, bukan satu terjemahan untuk satu kata Inggris, dan tidak diganti dengan cari-ganti global.
6. Data **riil → sintetis paket → simulasi sendiri**; status data selalu disebut; batasan data di prakata.
7. **Gaya buku ajar** (`references/gaya-buku-ajar.md`): menyapa pembaca dengan *kita* (keputusan penulis 2026-11-10), semi-formal (kosakata baku, kalimat pendek), istilah dijelaskan langsung dan masuk glosarium, sitasi seperlunya di versi akhir. Setiap bab punya **pengantar menarik** (studi kasus nyata atau cerita pendek), **subbab ringkas**, dan **rangkuman** di akhir.
8. 5W1H dipakai sebagai **daftar periksa perencanaan** (versi statistika: apa, mengapa, kapan dipakai, bagaimana menghitung, bagaimana menafsirkan, kapan gagal), bukan subjudul.

Rinci: `references/prinsip-buku-ajar.md` (ringkasan operasional kajian; daftar periksa butir 1–35), `references/aturan-gaya-dan-tampilan.md`, `references/istilah-statistika.md`.

## Siklus gabungan per subbab

Gaya bertanya dan gaya menjelaskan-ulang bekerja sebagai **satu siklus** di setiap subbab:

1. pertanyaan wajar pembaca yang dijawab subbab (tertulis di kerangka; di naskah boleh berupa masalah konkret, pengamatan, pernyataan inti, sambungan, atau kalimat tanya);
2. penjelasan tanpa notasi;
3. intuisi → rumus;
4. angka dari kode buku dan tafsirannya;
5. pertanyaan asumsi atau "kapan gagal" yang dijawab;
6. uji jelaskan-ulang oleh pembaca uji (peran 10–12).

Nama teknik tetap label internal dan G-LARANGAN tetap berlaku. Perancang kerangka mencantumkan keenam unsur per subbab (`agents/02-…`), penulis memeriksanya di daftar periksa (`agents/04-…`), dan G-PERTANYAAN (WARNING) menandai pembuka tanya yang berlebih atau berurutan (`references/harness-dan-gerbang.md`). Rinci: `references/prinsip-buku-ajar.md` bagian 3–4.

Hemat token (model per peran, gerbang sebelum agen, agen paralel terbatas): `agents/00-orkestrator.md`, bagian "Hemat token".

## Peran

Setiap peran punya berkas di `agents/` (masukan, keluaran, langkah, daftar periksa, kriteria lulus, larangan). Baca berkas peran sebelum menjalankannya; beri subagen jalur berkas, bukan ringkasan dari ingatan.

| No. | Peran | Berkas | Keluaran utama | Menyunting naskah? |
|---|---|---|---|---|
| 00 | Orkestrator | `agents/00-orkestrator.md` | `naskah/STATUS.md`, instruksi, render, komit | tidak |
| 01 | Perencana naskah | `agents/01-perencana-naskah.md` | `00-brief.md`, `KEPUTUSAN-RANCANGAN.md`, peta antarbuku | — |
| 02 | Perancang kerangka | `agents/02-perancang-kerangka.md` | `01-rancangan-rinci.md`, `03-kerangka/babXX.md` | — |
| 03 | Peninjau literatur | `agents/03-peninjau-literatur.md` | `pustaka.bib`, `referensi.json`, klaim, daftar unggahan; `ulasan/babXX-kajian-literatur.md`; kajian celah referensi baru | — |
| 04 | Penulis (dan penyunting), buku satu disiplin | `agents/04-penulis.md` | `babXX.qmd`, klaim, tindak lanjut ulasan | **ya** |
| 04a | Penulis ahli bidang (satu per disiplin), buku multidisiplin | `agents/04a-penulis-ahli-bidang.md` | `babXX-<kode>.qmd`, serah-terima | bagiannya saja |
| 04b | Penulis pemadu, buku multidisiplin | `agents/04b-penulis-pemadu.md` | `babXX.qmd` paduan, `babXX-pemaduan.md` | **ya** (tanpa mengubah substansi bidang) |
| 05 | Reviewer isi (klaim dan angka, lintas bidang) | `agents/05-reviewer-isi.md` | `ulasan/babXX-isi.md` | tidak |
| 06 | Reviewer rumus (ahli matematika, statistika matematis) | `agents/06-reviewer-rumus.md` | `ulasan/babXX-rumus.md` | tidak |
| 07 | Reviewer bahasa (ahli bahasa) | `agents/07-reviewer-bahasa.md` | `ulasan/babXX-bahasa.md` (mode sunting: bahasa saja; mode audit istilah) | hanya mode sunting |
| 08 | Reviewer kode (ahli komputasi dan pemrograman) | `agents/08-reviewer-kode.md` | `ulasan/babXX-kode.md` | tidak |
| 09 | Editor | `agents/09-editor.md` | `ulasan/babXX-editor.md`: keputusan atas temuan, daftar kerja | tidak |
| 10–12 | Pembaca pemula (uji independen **wajib** per bab), menengah, mahir | `agents/10-…`, `11-…`, `12-…` | `ulasan/babXX-pembaca-pemula-independen.md`, `babXX-pembaca-*.md` (MAYOR/MINOR) | tidak |
| 13 | Pembuat kunci jawaban | `agents/13-pembuat-kunci-jawaban.md` | `kunci-<buku>/kunci-babXX.qmd`, `temuan-soal.md` | bab kunci saja |
| 14 | Penyunting soal | `agents/14-penyunting-soal.md` | soal induk diperbaiki, status "Diterapkan" | soal induk saja |
| 15 | Pengaudit ilustrasi | `agents/15-pengaudit-ilustrasi.md` | `audit-ilustrasi.md`, gambar baru | rujukan gambar saja |
| 16 | Reviewer ahli pemodelan statistik | `agents/16-reviewer-pemodelan-statistik.md` | `ulasan/babXX-model.md` | tidak |
| 17 | Reviewer ahli *machine learning* | `agents/17-reviewer-machine-learning.md` | `ulasan/babXX-ml.md` | tidak |
| 18 | Reviewer ahli statistika resmi dan data survei | `agents/18-reviewer-statistika-resmi.md` | `ulasan/babXX-survei.md` | tidak |
| 19 | Reviewer ahli domain terapan (templat diisi bidangnya) | `agents/19-reviewer-domain-terapan.md` | `ulasan/babXX-<domain>.md` | tidak |
| 20 | Reviewer ahli pedagogi dan keterbacaan | `agents/20-reviewer-pedagogi.md` | `ulasan/babXX-pedagogi.md` | tidak |
| 21 | Penelaah pakar pendidikan dan penulisan buku ajar | `agents/21-penelaah-pakar-buku-ajar.md` | `ulasan/telaah-rancangan.md`, `ulasan/babXX-telaah.md`, `ulasan/telaah-buku.md` (rekomendasi kelayakan) | tidak |
| 22 | Penyunting gaya buku ajar (konteks bersih): telaah + tulis ulang komunikatif, semi-formal, istilah, rujukan seperlunya, struktur bab | `agents/22-penyunting-gaya-buku-ajar.md` | `gaya/babXX.qmd` (versi tulis ulang), `ulasan/babXX-gaya.md` | tidak (berkas terpisah) |
| 23 | Penerap revisi gaya (agen lain dari 22) | `agents/23-penerap-revisi-gaya.md` | `babXX.qmd` hasil penerapan, registri dan glosarium, tindak lanjut | **ya** |
| 24 | Editor penerbitan (buku utuh) | `agents/24-editor-penerbitan.md` | `ulasan/editor-penerbitan.md`: keputusan siap terbit, temuan, lembar gaya, daftar periksa produksi | tidak |
| 25 | Pemeriksa seri (definisi, istilah, notasi, rujuk silang lintas buku) | `agents/25-pemeriksa-seri.md` | `ulasan/babXX-periksa-seri.md` | tidak |
| 26 | Pemeriksa konsep dan definisi terhadap literatur (**wajib** per bab) | `agents/26-pemeriksa-konsep-definisi.md` | `ulasan/babXX-konsep.md` | tidak |

Peninjau (05–12, 16–22, 24–26, pemeriksa kunci) adalah **subagen baru berkonteks bersih** yang hanya membaca berkas. **Penelaah tidak pernah agen yang menyiapkan, menulis, atau memperbaiki bab itu**: orkestrator mencatat ID agen setiap peran di `naskah/penugasan.json`, dan G-PISAH-AGEN menolak yang rangkap. Peran 23 selalu agen lain dari 22.

**Cara menelaah.** Semua peninjau, juga 03 dalam mode kajian literatur, memakai satu metode dan satu format temuan di `references/telaah-pertanyaan.md`: satu kalimat inti per subbab, enam jenis pertanyaan (klarifikasi, asumsi, alasan sampai dua tingkat "mengapa", sudut pandang, implikasi, batas), hanya pertanyaan yang tidak terjawab dan dibutuhkan pembaca yang dilaporkan, dan setiap temuan memuat baris, kutipan, pertanyaan pembaca, MAYOR/MINOR, serta teks pengganti siap tempel. Pertanyaan khas bidang ada di setiap berkas peran. Tugas dan gerbang peran tetap berlaku.

**Model per peran.** Setiap peran punya model bawaan (opus, sonnet, haiku; fable sedang dievaluasi, belum bawaan), tabelnya di `agents/00-orkestrator.md` (Hemat token). Agar modelnya otomatis, pasang peran sebagai jenis agen Claude Code: `siapkan_proyek.py --pasang-agen` menyalin `claude-agents/buku-ajar-NN-*.md` ke `<proyek>/.claude/agents/` (bawaan: tidak dipasang). Tiap berkas hanya merujuk ke `agents/NN-*.md`; orkestrator boleh menaikkan atau menurunkan satu tingkat.

**Buku multidisiplin.** Bila isi buku memadukan beberapa disiplin (mis. statistika matematis, pemodelan statistik, komputasi, *machine learning*, statistika resmi/survei, ekonomi, kesehatan, spasial), setiap disiplin ditulis penulis ahli bidangnya (04a) hanya pada bagian yang ditugaskan rancangan, lalu penulis pemadu (04b) yang menguasai semua bidang buku menggabungkan dan melengkapinya menjadi satu bab. 04a + 04b menggantikan 04; untuk buku satu disiplin, 04 tetap dipakai. **Aturan penugasan reviewer**: setiap bagian ditinjau minimal oleh reviewer ahli disiplinnya + reviewer bahasa (07) + editor (09); reviewer tidak meninjau bagian yang ia tulis. Pemetaan bawaan: statistika matematis → 06; pemodelan statistik → 16; komputasi → 08; *machine learning* → 17; statistika resmi/survei → 18; ekonomi, kesehatan, spasial, domain lain → 19; pedagogi → 20 (wajib untuk multidisiplin); kelayakan sebagai buku ajar → 21 (wajib untuk setiap buku, pada rancangan, setiap bab, dan buku utuh); bahasa → 07; reviewer isi 05 memeriksa klaim dan angka seluruh bab; pemeriksa konsep 26 memeriksa definisi seluruh bab. Bila alat subagen tidak tersedia, jalankan peran berurutan dengan membaca ulang dari berkas dan tulis "tanpa isolasi konteks" di berkas ulasan. Penulis tidak pernah meninjau tulisannya sendiri.

## Alur tahap demi tahap

```
Proyek   : siapkan_proyek.py → uji_harness.sh hijau
Buku     : 01 brief ─▶ 03 sumber+registri ─▶ 02 rancangan rinci ─▶ 21 telaah rancangan (T1) ─▶ [persetujuan penulis]
Bab (A)  : 02 kerangka ─▶ 04 tulis ─▶ harness LULUS ─▶ 05–12 + 26 paralel (10 dan 26 WAJIB; 06 WAJIB bila ada rumus) ─▶ 09 putuskan
           ─▶ 03 kajian literatur + 25 periksa seri (bila teori ditulis/diperluas) ─▶ usulan untuk penulis bila perlu
           ─▶ 04 perbaiki (agen lain, periksa temuan dulu) ─▶ harness LULUS ─▶ 07 audit istilah ─▶ 21 telaah bab (T2, termasuk kesiapan latihan untuk kunci) ─▶ 09
           ─▶ perbaikan bila ada ─▶ 22 gaya buku ajar (tulis ulang; eyd → humanizer-id → eyd) ─▶ 23 periksa + terapkan ─▶ harness --tahap akhir LULUS
           ─▶ usulan untuk penulis ─▶ 00 render berurutan + G-RENDER/G-LOG/G-TEPI/G-PENGGALAN ─▶ komit
Bab multidisiplin: 02 kerangka+penugasan ─▶ 04a per disiplin (paralel) ─▶ harness bagian LULUS (semua) ─▶ 04b pemaduan
           ─▶ harness bab LULUS ─▶ ahli bidang + 05/07/20/26 + 10–12 paralel ─▶ 09 putuskan ─▶ perbaikan (ahli bergiliran | pemadu)
           ─▶ harness LULUS ─▶ render ─▶ komit
Tambahan: 03 kajian celah ─▶ penulis ─▶ 04 tambahan ─▶ harness ─▶ 05 ulasan tambahan (diff + kunci) ─▶ 13/14 ─▶ dikunci lagi
Kunci (C): 13 kunci ─▶ temuan-soal ─▶ 14 terapkan ke induk ─▶ 13 sesuaikan ─▶ pemeriksa independen
Keputusan baru (D): catat ─▶ gerbang/konfig + fikstur ─▶ audit semua buku ─▶ sunting paralel ─▶ render ─▶ REVISI.md
Ilustrasi (E): 15 audit ─▶ gambar ─▶ harness ─▶ render ─▶ pembaca/editor
Akhir    : render semua buku berurutan ─▶ anatomi/tipografi (butir 33–35) ─▶ 21 telaah buku utuh (T3)
           ─▶ 24 editor penerbitan ─▶ 23 perbaikan mekanis (substansi → loop A) ─▶ render ─▶ 24 periksa ulang ─▶ kemas_sumber.py
```

| Tahap | Gerbang keluar |
|---|---|
| Brief | butir wajib templat terisi; pembaca dan tiga profil uji; peta "satu topik, satu pemilik"; G-HALJUDUL pada `_quarto.yml` |
| Sumber | setiap kunci yang akan disitasi terverifikasi di `referensi.json`; kutipan klaim ada verbatim |
| Rancangan/kerangka | setiap subbab punya pertanyaan, penjelasan sederhana, sumber; enam pertanyaan perencanaan per metode; data per bab terperiksa (status Rd); latihan dapat dijawab pasti; persetujuan penulis untuk bab pertama |
| Brief/rancangan (multidisiplin) | peta disiplin; setiap subbab bertanda disiplin dengan penulis ahli, berkas bagian, reviewer ahli; tabel notasi dan istilah lintas disiplin |
| Bagian (multidisiplin) | setiap `babXX-<kode>.qmd` LULUS harness tanpa render; serah-terima lengkap |
| Pemaduan (multidisiplin) | semua bagian LULUS sebelum mulai; `babXX.qmd` LULUS; peta pemaduan lengkap; klaim pindah ke kunci bab; tidak ada butir "dikembalikan ke ahli" terbuka |
| Draf bab | `harness.py` LULUS tanpa render (semua gerbang aktif) |
| Gaya bab | versi tulis ulang 22 diperiksa dan diterapkan 23; `harness.py` **dan** `harness.py --tahap akhir` LULUS (G-GAYA-AJAR, G-STRUKTUR, G-RUMUS); setiap sitasi yang dipindah tercatat di registri; istilah baru ada di glosarium |
| Ulasan | laporan pembaca pemula independen dan pemeriksa konsep ada untuk bab itu; G-PISAH-AGEN tanpa temuan; tidak ada MAYOR terbuka; setiap temuan punya tindak lanjut tertulis (temuan keliru: "tidak diterapkan" dengan bukti); MINOR yang ditunda masuk usulan untuk penulis; (multidisiplin) setiap bagian ditinjau ahli disiplinnya + 07 + 09, tanpa swatinjau |
| Render | `harness.py --render` LULUS: G-RENDER, G-LOG, G-TAG, G-TEPI, G-PENGGALAN; tampilan PDF/Word diperiksa editor |
| Kunci | setiap latihan: pembahasan, Jawaban akhir, rubrik = 10; temuan soal Diterapkan/Diputuskan |
| Penerbitan | keputusan 24 *siap terbit* (atau perbaikan mekanis sudah diterapkan dan dirender ulang); tidak ada MAYOR terbuka; lembar gaya tersimpan |

## Harness engineering

Aturan yang dapat diperiksa mesin **wajib** menjadi gerbang yang dapat dieksekusi, bukan sekadar instruksi. Harness (`scripts/harness.py`, disalin ke `<proyek>/harness/`) menjalankan 33 gerbang per bab: kode berjalan dan lampiran mandiri (G-KODE, G-LAMPIRAN), angka inline (G-ANGKA), keluaran/lebar (G-KELUARAN, G-LEBAR-KODE, G-LEBAR-KELUARAN, G-BOCOR, G-PYTHON), rujukan dan sitasi (G-RUJUKAN, **G-RUJUKAN-SERI** untuk rujukan lintas buku dalam seri, G-SITASI, G-ATRIBUSI, **G-REFERENSI** dengan registri klaim berkutipan verbatim), tampilan dan struktur (G-JUDUL, G-PERSAMAAN, G-HALJUDUL, **G-RUMUS** untuk rumus dan simbol, **G-STRUKTUR** untuk pengantar, subbab ringkas, dan rangkuman), bahasa (G-EYD lewat skill eyd, G-KONJUNGSI, G-GAYA, G-PARAGRAF, G-SLOP, G-ISTILAH, G-LARANGAN, G-LN untuk ln di rumus naskah; **G-PISAH-AGEN** untuk penelaah yang bukan pembuat; **G-GAYA-AJAR** pada `--tahap akhir` untuk sapaan, panjang kalimat, dan kepadatan sitasi), dan render (G-RENDER, G-LOG untuk log LaTeX stabil, G-TAG untuk PDF bertag, G-TEPI, G-PENGGALAN).

```bash
python3 harness/harness.py --buku <buku> --bab babXX            # agen bab
python3 harness/harness.py --buku <buku> --bab babXX --render   # orkestrator, berurutan
python3 harness/harness.py --buku <buku> --bab babXX --tahap akhir  # sesudah tahap gaya (22–23)
bash harness/uji_harness.sh                                     # setiap kali harness/konfig berubah
```

- **Setiap keputusan gaya penulis yang dapat diperiksa mesin menjadi gerbang baru** (pola kata → `konfig.json`; struktur → fungsi `gerbang_x`), disertai **fikstur gagal** di `harness/uji-buku/` dan uji regresi hijau, lalu diaudit ke semua buku. Prosedur enam langkah: `references/harness-dan-gerbang.md` bagian 4.
- Pengecualian hanya di `pengecualian.json` dan wajib beralasan; tidak ada penghapusan massal.
- Lulus harness adalah syarat perlu, bukan bukti mutu: kebenaran isi, narasi gambar, ambang tipis, dan kepaduan diperiksa peninjau.

Rinci: `references/harness-dan-gerbang.md`, `scripts/README.md`.

## Looping engineering

Loop tertutup dengan kriteria berhenti, batas iterasi, eskalasi, dan jejak tertulis (`references/loop-kerja.md`):

| Loop | Isi | Berhenti bila | Batas | Eskalasi ke penulis |
|---|---|---|---|---|
| A bab | tulis → harness → ulasan independen paralel → editor → perbaikan → harness → render | `--render` LULUS, 0 MAYOR terbuka, semua temuan bertindak lanjut | 3 putaran ulasan; 6 percobaan per gerbang | MAYOR bertahan; perbaikan membuka MAYOR baru 2×; temuan menyentuh rancangan |
| A multidisiplin | tulis per bidang → harness bagian → pemaduan → harness bab → ulasan ahli paralel → editor → perbaikan ke ahli (substansi) atau pemadu (pemaduan) | kriteria A + semua bagian ditinjau ahlinya, 07, 09; butir "dikembalikan ke ahli" tertutup | seperti A; 2 bolak-balik pemadu ↔ ahli per butir | dua ahli berbeda pendapat → editor; menyangkut rancangan → penulis |
| B literatur | usul klaim → registri → G-REFERENSI → cek parafrase | semua sitasi terbukti | 3 putaran | sumber harus diunggah |
| C kunci → soal induk | temuan soal → penyunting soal → harness induk → kunci disesuaikan → pemeriksa | semua temuan Diterapkan/Diputuskan | 2 putaran | rumusan mengubah tujuan latihan |
| D keputusan → gerbang → audit | keputusan → gerbang + fikstur → audit semua buku → sunting → render → `REVISI.md` | semua buku LULUS gerbang baru | per kelompok bab | pola gerbang ambigu |
| E ilustrasi | audit → gambar → harness → render → periksa narasi | narasi cocok, harness LULUS | 2 putaran | — |
| F gaya bab | 22 telaah + tulis ulang → 23 bandingkan, periksa, terapkan → harness (draf + akhir) | kedua mode LULUS, semua temuan bertindak lanjut | 2 putaran | tulis ulang menggeser makna 2×; sapaan buku belum diputuskan |
| Tambahan bab dikunci | kajian celah → keputusan penulis → tambahan → harness → ulasan tambahan (diff + kunci) → kunci disesuaikan | harness induk dan kunci LULUS, 0 MAYOR, kunci selaras dengan bab | 2 putaran | tambahan BESAR; latihan berkunci berubah |
| G penerbitan | 24 telaah buku utuh → 23 perbaikan mekanis (substansi → loop A) → render → 24 periksa ulang | *siap terbit*, 0 MAYOR | 2 putaran | keputusan produksi (ISBN, penerbit), perubahan substansi |

Tindak lanjut ditulis penulis di bagian `## Tindak lanjut (tanggal)` setiap berkas ulasan; status putaran di `naskah/STATUS.md`.

**Uji pembaca pemula independen wajib per bab.** Di seri asal, audit yang dijalankan agen penulis-perbaikan sendiri ("tanpa isolasi konteks") melewatkan 35 MAYOR di 34 bab. Di antaranya ada kesalahan isi nyata (konvensi informasi Fisher, ekor *envelope* yang salah, pembulatan tabel, faktor Bayes dibaca sebagai peluang posterior). Karena itu, setiap bab dibaca pembaca 10 berkonteks bersih. Satu agen boleh membaca 3–5 bab berurutan dan menulis satu laporan per bab (`assets/templat-instruksi-pembaca-independen.md`). Temuan ditindaklanjuti agen **lain** yang memeriksa setiap temuan isi seperti reviewer isi (hitung ulang, registri) sebelum mengubah dan menulis "tidak diterapkan" beserta bukti bila temuan keliru (`assets/templat-instruksi-perbaikan-pembaca.md`).

**Telaah pakar → tindak lanjut → usulan untuk penulis.** Laporan penelaah 21 ditindaklanjuti penyunting; yang menyentuh keputusan penulis (cakupan, rancangan, notasi, istilah, suara penulis) dan MINOR yang ditunda dikumpulkan di bagian "Usulan untuk diputuskan penulis" dengan nilai bawaan sementara, lalu orkestrator menyajikannya bernomor dengan rekomendasi sehingga penulis cukup menjawab "setuju semua" atau per nomor (`references/loop-kerja.md`).

## Paralelisasi aman

- **Satu agen per berkas**; kelompok bab tanpa irisan; pembuat kunci dan penyunting soal tidak pernah menyunting berkas yang sama.
- **Buku multidisiplin**: satu penulis ahli per berkas bagian `babXX-<kode>.qmd` (paralel); pemaduan dimulai setelah **semua** bagian LULUS harness; ulasan ahli paralel setelah pemaduan; perbaikan substansi oleh ahli bergiliran pada `babXX.qmd`, lalu pemadu menyelaraskan. Bagian diarsipkan di `naskah/bagian/` bersama serah-terima dan laporan pemaduan.
- Berkas bersama (`harness/klaim.json`, `pengecualian.json`) hanya lewat `flock <scratchpad>/klaim.lock`, mengganti entri bab sendiri.
- Brief setiap agen menyebut **kepemilikan berkas**; komit berkas sendiri dengan `git commit -- <path>`, registri bersama di-*stage* per bagian, tanpa reset, stash, atau amend; perubahan sesi lain dilaporkan, tidak disentuh (`agents/00-orkestrator.md`, Titik simpan git).
- Agen bab **tidak** menjalankan `--render` dan tidak mengubah `_quarto.yml`, `harness/`, `_bersama/`, bab/buku lain.
- **Render berurutan** oleh orkestrator, satu buku sekali jalan, PDF + Word dalam satu `quarto render`.
- Cache model dan parquet bernama unik per bab; peninjau menghitung ulang di subfolder scratchpad sendiri.
- **Pemulihan setelah batas pemakaian atau kontainer dimulai ulang**: kirim **pesan ke agen yang sama** (bukan agen baru) dengan menyebut langkah terakhirnya; anggap proses latar (render, rajut) mati; baca `STATUS.md`, `git status/log`, laporan harness; bersihkan kunci basi; jalankan ulang harness bab "sedang dikerjakan".
- **Titik simpan git** setelah setiap bab lulus, setiap putaran sunting, setiap perubahan harness (dengan fikstur), dan setiap render; jangan komit `fit/`, `_book/`, `build/`, `harness/sumber/`.

Rinci: `agents/00-orkestrator.md`.

## Kriteria selesai

- **Bab**: kriteria berhenti loop A terpenuhi; bab ada di `chapters` dan `lampiran-kode/README.md`; halaman sebenarnya tercatat; komit.
- **Buku**: semua bab selesai; prakata (tujuan, pembaca, cara pakai, "Data yang digunakan dan batasannya"); lampiran Sumber Data; daftar pustaka; halaman hak cipta (data yang belum ada ditulis "belum ditetapkan"; fon beserta lisensinya), pengungkapan konflik kepentingan bila penulis membuat atau memelihara paket yang dipakai (jalur alternatif tetap lengkap), glosarium, indeks (PDF), riwayat hidup penulis dari sumber resmi; anatomi dan tipografi (butir 33–35); tanpa subjudul buku; "Draf revisi ke-N" dan `REVISI.md` mutakhir; render bersih PDF dan Word.
- **Kunci**: setiap latihan induk berpembahasan dan berubrik 10; pemeriksa independen tanpa MAYOR; temuan soal tertutup.
- Laporan ke penulis menyebut yang belum terverifikasi; jangan menyatakan selesai sebelum gerbang lulus.

## Skill pendukung

- **eyd** (wajib untuk naskah Indonesia): `periksa.py` milik skill eyd dipanggil G-EYD; reviewer bahasa dan peran 22 memakai rujukan skill eyd (`kalimat-efektif.md`, `kata-hubung.md`, `inventaris-kesalahan.md`, `istilah-dan-kbbi.md`, `pemenggalan-kata.md`, `singkatan-akronim.md`). Bila tidak terpasang, G-EYD gagal terbaca: set `SKILL_EYD` atau laporkan bahwa pemeriksaan EYD otomatis tidak berjalan.
- **humanizer-id** (wajib untuk naskah Indonesia): membuang pola tulisan mesin tanpa mengarang fakta (G-SLOP hanya menangkap frasa). Urutan tetap **eyd → humanizer-id → eyd**: reviewer bahasa (07) di mode sunting dan penyunting gaya (22) di tahap gaya menjalankannya; penerap revisi (23) memastikan angka, rumus, sitasi, label, dan makna tidak berubah. `siapkan_proyek.py` memeriksa keberadaannya (`SKILL_HUMANIZER` bila tidak ditemukan otomatis).
- **buku-praktikum**: untuk modul praktikum kecil atau petunjuk praktikum per pertemuan. Pemeriksa penurunan `cek_turunan.py` ikut di skill ini, jadi reviewer rumus tidak bergantung pada skill itu. Untuk seri buku dengan keputusan penulis yang terus bertambah, pakai skill ini.
- **dataviz**: dibaca sebelum kode gambar pertama proyek (palet, kontras, bentuk grafik); konvensi gambar buku tetap di `references/ilustrasi.md`.
- **docx / pdf**: memeriksa atau memperbaiki keluaran Word (gaya *Body Text*/*First Paragraph*, pemenggalan, bahasa id-ID) dan PDF (ekstraksi teks, halaman bab) setelah render.
- Skill riset (mis. deep-research) boleh dipakai peninjau literatur untuk menemukan sumber, tetapi hasilnya tetap masuk registri dengan kutipan dari teks yang dibuka.

## Berkas rujukan

| Berkas | Isi | Dibaca oleh |
|---|---|---|
| `references/prinsip-buku-ajar.md` | ringkasan operasional kajian; 5W1H; Permendikbudristek 22/2022; daftar periksa 35 butir | 02, 04, 04a, 04b, 05–12, 16–21 |
| `references/kajian-prinsip-buku-ajar.md` | kajian lengkap (status sumber [A]/[S]/[A, terverifikasi]) | bila perlu dasar |
| `references/gaya-buku-ajar.md` | gaya komunikatif–interaktif, semi-formal, penjelasan istilah, rujukan seperlunya, struktur bab (pengantar, subbab ringkas, rangkuman), ukuran G-GAYA-AJAR | 04, 22, 23, 24, 09 |
| `references/rumus-dan-simbol.md` | rumus sebagai bagian kalimat, tipografi ISO 80000-2, pemenggalan rumus, keterangan dan konsistensi simbol, kode R1–R12 `cek_rumus.py` | 04, 06, 22, 23 |
| `references/aturan-gaya-dan-tampilan.md` | semua keputusan gaya bawaan: prosa, judul, tabel/gambar, rumus, sitasi, angka/kode, struktur bab, cetak, halaman judul, anatomi buku, bahasa | semua |
| `references/istilah-statistika.md` | kebijakan istilah, keputusan bawaan, prior yang bergantung pada data, jembatan istilah | 01, 04, 07, 09, 25 |
| `references/data-dan-sumber.md` | urutan data, status data, data diketik dari artikel, peta, prakata; registri klaim dan identitas; daftar unggah A–D; wiki referensi dan konversi PDF | 01–05, 13 |
| `references/harness-dan-gerbang.md` | setiap gerbang, lingkungan dan versi paket, konfig, menambah gerbang (aturan G-ISTILAH "bukan X"), registri aman, render | 00, 04, 08 |
| `references/loop-kerja.md` | loop A–E (dan A multidisiplin), kajian literatur dan periksa seri, audit istilah, tambahan pada bab yang dikunci, kriteria berhenti, batas, eskalasi, penyimpanan bagian, format ulasan | 00, 03, 04a, 04b, 09, 25, peninjau |
| `references/kunci-jawaban.md` | bentuk kunci, rubrik, temuan soal, pemeriksaan kunci | 13, 14 |
| `references/ilustrasi.md` | jalur Python/TikZ, keterangan, audit | 04, 15 |
| `references/pelajaran-proyek.md` | kesalahan berulang dan pencegahannya | 04, 05, 08, 09 |

Templat di `assets/`: brief, rancangan rinci, kerangka bab, serah-terima bagian, laporan pemaduan, bab `.qmd` dan bab kunci `.qmd` (keduanya lulus harness), laporan ulasan, temuan soal, instruksi pembaca independen dan instruksi perbaikan, `KEPUTUSAN-RANCANGAN`, `REVISI`, `STATUS`, `_quarto.yml` (`latex-min-runs: 4`), `preamble.tex` (`\endhead` longtable, cegah baris yatim/janda), `hak-cipta.tex` (fon dan lisensinya), `tikz-preamble.tex`, `konfig.json` (termasuk `huruf`, `profil`, `ukuran`, `batas_kode`, `batas_keluaran`), `apa.csl`, `reference-b5.docx`, `reference-b5-windows.docx` (Times New Roman/Courier New/Cambria Math). Opsi huruf, profil penerbit, dan ukuran buku diterapkan `scripts/huruf.py` (aturan-gaya bagian 8, "Huruf dan templat penerbit").

## Kemasan akhir

1. Render semua buku (induk lalu kunci) berurutan dengan `--render`; semua gerbang render lulus.
1a. Editor penerbitan (24) menelaah buku utuh; perbaikan mekanis diterapkan (23), render ulang, periksa ulang sampai *siap terbit*.
2. Editor memeriksa butir 33–35 per buku; hapus tanda air dan set `DRAF=0` hanya untuk versi terbit yang diputuskan penulis.
3. `python3 harness/kemas_sumber.py <folder>` → `<proyek>-<buku>-sumber.zip` per buku (induk + kunci + folder bersama + lampiran kode, tanpa sumber berhak cipta, cache, dan berkas antara) dengan `BANGUN.md`.
4. Komit akhir; laporan ke penulis: berkas PDF/Word, zip, status gerbang, keputusan terbuka.
