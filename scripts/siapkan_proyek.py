#!/usr/bin/env python3
"""Siapkan tata letak proyek buku ajar dari skill buku-ajar.

Membuat (tanpa menimpa berkas yang sudah ada, kecuali --timpa):
  <proyek>/harness/       harness.py, referensi.py, penggalan.py, cek_rumus.py, kemas_sumber.py,
                          selaras_angka.py,
                          uji_harness.sh, uji-buku/, klaim.json, referensi.json,
                          pengecualian.json, konfig.json, sumber/, laporan/
  <proyek>/_bersama/      gaya_gambar.py, huruf.py, catatan.lua, bahasa-asing.lua, word-otomatis.lua,
                          zotero-word.lua,
                          tikz-preamble.tex, preamble.tex, doc-class.tex, hak-cipta.tex,
                          apa.csl, reference-b5.docx, reference-b5-windows.docx
  <proyek>/KEPUTUSAN-RANCANGAN.md, REVISI.md, .gitignore
  <proyek>/<buku>/        _quarto.yml, pustaka.bib, index.qmd, references.qmd,
                          naskah/{00-brief.md, 01-rancangan-rinci.md, keputusan-istilah.md,
                          STATUS.md, penugasan.json, 03-kerangka/, ulasan/}
  <proyek>/lampiran-kode/<buku>/
  <proyek>/.claude/agents/  (hanya dengan --pasang-agen) buku-ajar-NN-*.md: peran skill sebagai
                          jenis agen Claude Code dengan model bawaan per peran (claude-agents/)

Pemakaian:
  python3 <skill>/scripts/siapkan_proyek.py --proyek ~/sumber/seri-x --buku buku1 \
      --judul "Dasar-Dasar Statistika" --penulis "Nama Penulis" [--huruf springer --profil springer --ukuran 6x9]
  python3 <skill>/scripts/siapkan_proyek.py --proyek ~/sumber/seri-x --buku kunci-buku1 \
      --judul "Kunci Jawaban dan Pembahasan untuk Pengajar"
"""
import argparse
import json
import shutil
from datetime import date
from pathlib import Path

SKILL = Path(__file__).resolve().parent.parent
SKRIP = SKILL / "scripts"
ASET = SKILL / "assets"


def salin(sumber, tujuan, timpa):
    tujuan.parent.mkdir(parents=True, exist_ok=True)
    if tujuan.exists() and not timpa:
        print(f"  ada, dilewati: {tujuan}")
        return
    if sumber.is_dir():
        shutil.copytree(sumber, tujuan, dirs_exist_ok=True)
    else:
        shutil.copy(sumber, tujuan)
    print(f"  dibuat: {tujuan}")


def tulis(tujuan, isi, timpa):
    tujuan.parent.mkdir(parents=True, exist_ok=True)
    if tujuan.exists() and not timpa:
        print(f"  ada, dilewati: {tujuan}")
        return
    tujuan.write_text(isi, encoding="utf-8")
    print(f"  dibuat: {tujuan}")


# Skill pendukung: eyd (G-EYD) dan humanizer-id (tahap bahasa dan gaya:
# eyd -> humanizer-id -> eyd) wajib untuk naskah Indonesia; dataviz dianjurkan.
DEPENDENSI = [("eyd", "SKILL_EYD", "scripts/periksa.py", True),
              ("humanizer-id", "SKILL_HUMANIZER", "SKILL.md", True),
              ("dataviz", "SKILL_DATAVIZ", "SKILL.md", False)]


def cari_skill(nama, env, berkas):
    """Lokasi berkas skill: variabel lingkungan, lalu folder skill dan plugin yang dikenal."""
    import os
    if os.environ.get(env):
        return Path(os.environ[env])
    rumah = Path.home() / ".claude"
    calon = [rumah / "skills" / nama / berkas, Path("/mnt/skills/plugins") / nama / berkas]
    calon += sorted((rumah / "plugins").glob(f"**/skills/{nama}/{berkas}"))
    return next((c for c in calon if c.exists() and ".trash" not in c.parts), None)


def cek_dependensi():
    kurang_wajib = []
    for nama, env, berkas, wajib in DEPENDENSI:
        letak = cari_skill(nama, env, berkas)
        status = f"ada: {letak}" if letak else ("TIDAK ADA (wajib)" if wajib else "tidak ada (dianjurkan)")
        print(f"  skill {nama}: {status}")
        if wajib and not letak:
            kurang_wajib.append(f"{nama} (atau set {env})")
    if kurang_wajib:
        print("  PERINGATAN: pasang skill wajib sebelum menulis bab: " + ", ".join(kurang_wajib))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--proyek", required=True)
    ap.add_argument("--buku", required=True, help="nama folder buku, mis. buku1 atau kunci-buku1")
    ap.add_argument("--judul", required=True)
    ap.add_argument("--penulis", default="Nama Penulis (tanpa gelar)")
    ap.add_argument("--timpa", action="store_true")
    ap.add_argument("--pasang-agen", action="store_true",
                    help="salin claude-agents/*.md ke <proyek>/.claude/agents/ (bawaan: tidak)")
    ap.add_argument("--huruf", help="opsi huruf: libertinus (bawaan), springer, crc, stix")
    ap.add_argument("--profil", help="profil penerbit: seri (bawaan), springer, crc, wiley")
    ap.add_argument("--ukuran", help="ukuran buku: b5 (bawaan), unesco, a5, a4, 6x9, 7x10")
    ap.add_argument("--docx-huruf", choices=["", "windows"],
                    help="gaya Word huruf Windows (otomatis untuk --huruf springer)")
    a = ap.parse_args()
    P = Path(a.proyek).expanduser().resolve()
    B = P / a.buku
    t = a.timpa
    print(f"Proyek {P}, buku {a.buku}")

    # harness
    for f in ["harness.py", "referensi.py", "penggalan.py", "cek_rumus.py", "cek_turunan.py", "kemas_sumber.py", "selaras_angka.py",
              "uji_harness.sh", "uji_agen.py"]:
        salin(SKRIP / f, P / "harness" / f, t)
    salin(SKRIP / "uji-buku", P / "harness" / "uji-buku", t)
    tulis(P / "harness" / "klaim.json", "[]\n", False)
    tulis(P / "harness" / "referensi.json", "{}\n", False)
    tulis(P / "harness" / "pengecualian.json", json.dumps(
        {"angka-tetap": {}, "eyd-abaikan": [], "gaya-abaikan": [], "konjungsi-abaikan": [],
         "larangan-abaikan": [], "istilah-abaikan": [], "ln-abaikan": []}, indent=1) + "\n", False)
    salin(ASET / "konfig.json", P / "harness" / "konfig.json", False)
    tulis(P / "harness" / "skill-asal.txt", str(SKILL) + "\n", True)
    (P / "harness" / "sumber").mkdir(parents=True, exist_ok=True)
    (P / "harness" / "laporan").mkdir(parents=True, exist_ok=True)

    # folder bersama
    for f in ["gaya_gambar.py", "huruf.py", "catatan.lua", "bahasa-asing.lua", "word-otomatis.lua",
              "zotero-word.lua"]:
        salin(SKRIP / f, P / "_bersama" / f, t)
    for f in ["tikz-preamble.tex", "preamble.tex", "doc-class.tex", "apa.csl",
              "reference-b5.docx", "reference-b5-windows.docx", "hak-cipta.tex"]:
        salin(ASET / f, P / "_bersama" / f, t)

    # dokumen proyek
    salin(ASET / "templat-KEPUTUSAN-RANCANGAN.md", P / "KEPUTUSAN-RANCANGAN.md", False)
    salin(ASET / "templat-REVISI.md", P / "REVISI.md", False)
    tulis(P / ".gitignore", "\n".join([
        "_book/", "build/", ".quarto/", "fit/", "*_files/", "__pycache__/",
        "harness/sumber/", "harness/laporan/", "harness/skill-asal.txt", "*.log", "*.aux", "*.rds", ""]), False)

    # jenis agen Claude Code (opsional)
    if a.pasang_agen:
        for f in sorted((SKILL / "claude-agents").glob("*.md")):
            salin(f, P / ".claude" / "agents" / f.name, t)

    # buku
    q = (ASET / "_quarto.yml").read_text(encoding="utf-8")
    q = q.replace('"JUDUL BUKU"', json.dumps(a.judul, ensure_ascii=False))
    q = q.replace('"PENULIS"', json.dumps(a.penulis, ensure_ascii=False))
    q = q.replace("{JUDUL BUKU}{PENULIS}{2026}", "{" + a.judul + "}{" + a.penulis + "}{" + f"{date.today():%Y}" + "}")
    q = q.replace('date: "2026-11-07"', f'date: "{date.today():%Y-%m-%d}"')
    tulis(B / "_quarto.yml", q, t)
    tulis(B / "pustaka.bib", "", False)
    tulis(B / "index.qmd", "# Prakata {.unnumbered}\n\nTujuan penulisan, pembaca sasaran, "
          "keunggulan buku, dan cara memakai buku ini.\n\n## Data yang digunakan dan batasannya "
          "{.unnumbered}\n\nJenis data (riil, sintetis paket, simulasi), alasannya, dan rujukan ke "
          "lampiran Sumber Data.\n\n"
          "<!-- Halaman hak cipta versi Word: word-otomatis.lua memindahkannya ke sesudah halaman\n"
          "     judul dan sebelum Daftar Isi (PDF memakai hak-cipta.tex). -->\n"
          "::: {.content-visible when-format=\"docx\"}\n::: {custom-style=\"Hak Cipta\"}\n"
          f"**{a.judul}**\\\n{a.penulis}\n\n"
          f"Hak cipta © {date.today():%Y} {a.penulis}. Penerbit: belum ditetapkan. "
          "ISBN: belum ditetapkan.\n\n"
          "Huruf dan lisensinya: samakan dengan halaman hak cipta PDF (_bersama/hak-cipta.tex).\n"
          ":::\n:::\n", False)
    tulis(B / "references.qmd", "# Daftar Pustaka {.unnumbered}\n\n::: {#refs}\n:::\n", False)
    N = B / "naskah"
    salin(ASET / "templat-brief.md", N / "00-brief.md", False)
    salin(ASET / "templat-rancangan-rinci.md", N / "01-rancangan-rinci.md", False)
    salin(ASET / "templat-STATUS.md", N / "STATUS.md", False)
    tulis(N / "penugasan.json", "{}\n", False)
    tulis(N / "keputusan-istilah.md", "# Keputusan istilah\n\nLihat skill buku-ajar "
          "references/istilah-statistika.md (format tabel dan keputusan bawaan).\n\n"
          "| Istilah Inggris | Bentuk di buku | Keputusan | Alasan | Bab |\n"
          "| --- | --- | --- | --- | --- |\n", False)
    if a.buku.startswith("kunci-"):
        salin(ASET / "templat-temuan-soal.md", N / "temuan-soal.md", False)
    (N / "03-kerangka").mkdir(parents=True, exist_ok=True)
    (N / "ulasan").mkdir(parents=True, exist_ok=True)
    (P / "lampiran-kode" / a.buku).mkdir(parents=True, exist_ok=True)

    # Opsi huruf dan profil: satu kunci di harness/konfig.json, lalu blok
    # bertanda di _quarto.yml dan _bersama/*.tex ditulis ulang (huruf.py).
    import importlib.util
    spek = importlib.util.spec_from_file_location("huruf", SKRIP / "huruf.py")
    huruf = importlib.util.module_from_spec(spek)
    spek.loader.exec_module(huruf)
    kb = P / "harness" / "konfig.json"
    k = json.loads(kb.read_text(encoding="utf-8"))
    for kunci, nilai in [("huruf", a.huruf), ("profil", a.profil), ("ukuran", a.ukuran),
                         ("docx_huruf", a.docx_huruf)]:
        if nilai is not None:
            k[kunci] = nilai
    k.setdefault("huruf", huruf.BAWAAN)
    k.setdefault("profil", huruf.PROFIL_BAWAAN)
    k.setdefault("docx_huruf", "")
    k.setdefault("ukuran", huruf.UKURAN_BAWAAN)
    huruf.opsi(k["huruf"])
    huruf.profil(k["profil"])
    huruf.ukuran(k["ukuran"])
    kb.write_text(json.dumps(k, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    for f in huruf.terapkan(P, [a.buku]):
        print(f"  huruf: {f}")
    print(f"  huruf {k['huruf']}, profil {k['profil']}, ukuran {k['ukuran']}, "
          f"Word {huruf.nama_docx(k['huruf'], k['profil'], k['docx_huruf'], k['ukuran'])[0]}")
    cek_dependensi()
    print("Selesai. Langkah berikut: isi naskah/00-brief.md, sesuaikan harness/konfig.json, "
          "lalu jalankan: bash harness/uji_harness.sh")


if __name__ == "__main__":
    main()
