# Ulasan <peran> — Bab N "<judul bab>" (<tanggal>)

Peran: <reviewer isi | rumus (ahli matematika) | konsep dan definisi | bahasa | kode | ahli pemodelan statistik | ahli *machine learning* | ahli statistika resmi | ahli domain <bidang> | ahli pedagogi | pembaca pemula | menengah | mahir | editor>, konteks bersih, hanya membaca.
Bagian yang ditinjau (buku multidisiplin, dari peta pemaduan): <subbab dan disiplinnya>; peninjau bukan penulis bagian itu.
Profil (khusus pembaca): <…>.
Yang dibaca: `babNN.qmd` (<n> baris), `build/babNN.knit.md`, <parquet/fit/sumber>, PDF `_book/<…>.pdf` hlm. cetak <a–b> (<n> halaman; anggaran <m>).
Yang tidak dijalankan: harness dan render (peninjau tidak menjalankannya); hitung ulang di `<scratchpad>/periksa-<buku>-NN/`.
Agen: <ID dari orkestrator, sama dengan `naskah/penugasan.json`>; bukan penyiap sumber, penulis, atau penyunting bab ini.
Isolasi: <subagen baru | tanpa isolasi konteks (dibaca ulang dari berkas)>.

Kesan umum (2–3 kalimat).

<!-- Metode dan format temuan: references/telaah-pertanyaan.md di skill buku-ajar. Laporkan
hanya pertanyaan pembaca yang tidak terjawab dan dibutuhkan untuk melanjutkan membaca,
ditambah kesalahan yang terbukti (rumus, angka, kode, kaidah). -->

## Kalimat inti per subbab

- N.1: <satu kalimat, disusun hanya dari naskah; tulis "tidak dapat disusun" bila gagal dan jadikan temuan>

## Ringkasan

| Pemeriksaan | Hasil |
| --- | --- |
| … | … |

Temuan: **<n> MAYOR**, **<m> MINOR**.

## Tabel penurunan (reviewer rumus)

| Baris | Operasi | Asumsi | Cara periksa | Hasil |
| --- | --- | --- | --- | --- |
| … | … | … | <simbolik, numerik, rujukan> | … |

## Tabel konsep (pemeriksa konsep dan definisi)

| Konsep (baris) | Definisi di bab | Definisi sumber (kutipan, kunci, halaman) | Unsur yang berbeda | Status |
| --- | --- | --- | --- | --- |
| … | … | … | … | … |

## MAYOR

**M1. <judul temuan singkat>** (baris <n>[, PDF hlm. <p>]).
Kutipan: "<teks qmd, persis>".
Pertanyaan pembaca: "<yang tidak terjawab>" (<klarifikasi | asumsi | alasan | sudut pandang | implikasi | batas | pembuka>); bila isinya salah, pertanyaan yang menghadapkan kesalahan itu dengan bukti (selalu berupa pertanyaan).
Masalah: <mengapa salah/menyesatkan, dengan angka hitung ulang atau bukti; periksa dulu paragraf lain, kotak, gambar, dan bab yang dirujuk>.
Teks pengganti: "<siap tempel>" (atau kode/tindakan yang dapat langsung dikerjakan; tandai bila menyentuh kalimat bersitasi).
Sasaran perbaikan (multidisiplin): <ahli `<kode>` (substansi bidang) | pemadu (jembatan, notasi lintas bagian, alur, bahasa)>.

## MINOR

1. **Baris <n>, <jenis>.** Kutipan: "<…>". Pertanyaan pembaca: "<…>". Teks pengganti: "<…>".

## Pembuka berupa kalimat tanya (reviewer pedagogi dan penyunting gaya; peran lain bila mengganggu)

| Baris | Kalimat pembuka | Putusan (PERTAHANKAN/UBAH) | Alasan | Pembuka pengganti |
| --- | --- | --- | --- | --- |
| … | … | … | … | … |

## Ambang yang diperiksa dan aman (reviewer isi/kode)

<nilai vs ambang untuk setiap kalimat bersyarat>

## Penjelasan ulang per subbab (pembaca pemula)

- N.1: <≤ 5 kalimat dengan kata sendiri>; cocok/berbeda dengan maksud kerangka: <…>

## Subbab yang diperiksa dan tidak bermasalah

- N.2, N.5, …

## Yang sudah baik

- …

## Tindak lanjut (<tanggal>)  <!-- diisi penulis bab (multidisiplin: ahli atau pemadu yang memperbaiki), bukan peninjau -->

- M1 — diperbaiki (<penulis | ahli `<kode>` | pemadu>): <apa yang diubah, baris>.
- MINOR 3 — tidak diterapkan: <alasan>.
- MINOR 5 — diajukan ke penulis buku: <butir keputusan>.

Harness `--render` LULUS (<tanggal>); bab di PDF hlm. <a–b> (<n> halaman), tanpa "??".
