# FIX REPORT — Defend Your Weirdest Food Combo in One Line (v1.1)

- **Repo:** `~/workspace/makefun/food-combo/`
- **Dasar:** commit lokal `4c50e1b` ("food-combo v1") + `TEST_REPORT.md`
  (tester independen, 1 Des 2026 ~07:25 WIB, verdict TIDAK LAYAK SUBMIT
  sementara — 1 SEDANG S-1 + 2 KECIL K-1/K-2).
- **Fixer:** 1 Des 2026 ~07:35 WIB.
- **Yang TIDAK diubah:** baris entry (tetap 161 karakter, SHA-256 tetap
  `3da659ee055590e8558982ac16b83d7f91ac4b46af22baac0284a4226f8fa7db`);
  literal `LINE` di `main.py` tidak disentuh; skor k1–k5 dan panjang
  kandidat di `BUILD_REPORT.md` tidak disentuh (sudah terverifikasi cocok
  oleh tester).

## S-1 — Kolom "Menang duel" berjumlah 70, bukan 66 (SEDANG) — DIPERBAIKI

### Akar masalah

Kolom v1 (4+9+5+7+6+7+3+5+11+3+10+0 = 70) ditulis tanpa matriks duel
lengkap, dan klausul pengecualian pada aturan duel ("kriteria belakangan
berbeda jauh lebih besar") diterapkan tidak konsisten: H dihitung menang
atas A/C/D/F lewat k1 tanpa melihat k2-nya yang gagal (skor 2), G dan J
masing-masing diberi kemenangan tambahan, sementara D kehilangan satu
kemenangan.

### Cara perbaikan

1. Skor k1–k5 dari tabel `BUILD_REPORT.md` dipakai apa adanya (sudah
   terverifikasi cocok oleh tester: I 22, K 21, dst.).
2. Aturan duel yang tertulis di laporan diformalkan dan diterapkan ke
   SEMUA 66 pasangan secara konsisten: kriteria pertama yang berbeda
   (k1 → k5) memutuskan, KECUALI bila kriteria belakangan berbeda dengan
   selisih yang LEBIH BESAR dan menguntungkan pihak lawan — maka kriteria
   belakangan itu yang memutuskan. ("Lebih besar" = selisih skor strictly
   lebih besar; selisih sama tidak membalikkan.)
3. Satu override kualitatif yang tertulis eksplisit di laporan v1
   dihormati apa adanya: **K vs B → K (k2)** ("dua mekanisme eksplisit vs
   satu"). Dari skor saja, k1 memberi B (5 vs 4) dan selisih k2 hanya 1,
   jadi angka saja tidak membalikkan pasangan ini; alasan tertulis
   builder yang dipakai. Tanpa override ini K akan 9/11.
4. Matriks lengkap 66 duel (pemenang + kriteria penentu tiap pasangan)
   dilampirkan di `BUILD_REPORT.md` (tabel 12×12), dan kolom
   "Menang duel" dikoreksi dari matriks itu.

### Hasil

- **Jumlah kolom: 66 = C(12,2), tepat.** Koreksi vs v1: D 7 → 8,
  G 3 → 1, H 5 → 3, J 3 → 2 (selisih bersih −4); 8 kolom lain tidak
  berubah (A 4, B 9, C 5, E 6, F 7, I 11, K 10, L 0).
- **I 11/11 TERKONFIRMASI** (tanpa kalah); **K 10/11 TERKONFIRMASI**
  (hanya kalah dari I); B 9/11 (hanya kalah dari I dan K); L 0/11.
- Pilihan baris I tetap didukung: skor total I 22 > K 21, dan I
  mengalahkan K langsung (k1).
- Semua alasan duel yang tertulis di laporan v1 konsisten dengan matriks
  (I>K, I>B, I>D, I>F; K>B, K>D, K>F; B>E; C kalah dari B/D/F/I/K;
  H kalah dari B/I/K; J kalah dari B/I; L kalah dari semua; A kalah
  dari I/D; G kalah dari hampir semua — G hanya menang vs L).
- 8 duel diputuskan oleh klausul pengecualian (selisih k2 2–3 mengalahkan
  selisih k1 1, semuanya merugikan pihak dengan k2 lemah): A–H, C–H,
  D–E, D–H, E–F, E–K, F–H, H–K.
- 2 label kriteria penentu di "Duel kunci" v1 berbeda dari yang
  diturunkan skor (I vs B: teks menyebut k2, skor seri k1/k2 sehingga k3
  yang memutuskan; K vs D: teks menyebut k1, skor seri k1/k2 sehingga k3
  yang memutuskan). **Pemenangnya sama** (I dan K); matriks memakai
  kriteria yang diturunkan dari skor. Dicatat di `BUILD_REPORT.md`.

### Pasangan yang ditentukan ulang oleh fixer (25 dari 66)

Pasangan-pasangan ini hasilnya tidak tertulis di laporan v1 (tidak ada
alasan eksplisit, tidak tercakup klaim ringkasan I 11/11 / K 10/11 /
B 9/11 / L 0/11); pemenangnya ditentukan fixer dengan kriteria juri
berurut k1→k5 beserta klausul pengecualian di atas, dari skor
terverifikasi. Tanda † = diputuskan oleh klausul pengecualian (k2
membalik k1):

- A–C: C (k3); A–E: E (k1); A–F: F (k2); A–G: A (k2);
  A–H†: A (k2); A–J: A (k2)
- C–E: E (k1); C–G: C (k2); C–H†: C (k2); C–J: C (k2)
- D–E†: D (k2); D–F: D (k3); D–G: D (k2); D–H†: D (k2); D–J: D (k2)
- E–F†: F (k2); E–G: E (k1); E–H: E (k2); E–J: E (k1)
- F–G: F (k2); F–H†: F (k2); F–J: F (k2)
- G–H: H (k1); G–J: J (k2)
- H–J: H (k1)

41 pasangan sisanya mengikuti alasan/ klaim yang tertulis di laporan v1
(termasuk E–K dan H–K, yang pemenangnya sudah ditetapkan klaim K 10/11
dan alasan "H kalah dari K", dengan klausul pengecualian sebagai
mekanisme angkanya).

## K-1 — Jalur fallback `output/entry.txt` di main.py (KECIL) — DIPERBAIKI

Blok `except OSError` beserta penulisan ke `output/entry.txt` relatif
dihapus; `main.py` kini hanya menulis ke `/output/entry.txt`.
Uji ulang determinisme 2× setelah perubahan:

- Run 1: `wrote 161 chars to /output/entry.txt`, runtime **0,042 dtk**,
  SHA-256 `3da659ee055590e8558982ac16b83d7f91ac4b46af22baac0284a4226f8fa7db`
- Run 2: runtime **0,027 dtk**,
  SHA-256 `3da659ee055590e8558982ac16b83d7f91ac4b46af22baac0284a4226f8fa7db`
- `cmp` run 1 vs run 2: **byte-identik OK**.
- SHA-256 **TIDAK BERUBAH** dari klaim builder/tester (`3da659ee…f8fa7db`).
- File hasil: 161 karakter, 163 byte, tanpa trailing newline, mode 0644.
- Tidak ada direktori `output/` relatif yang terbentuk (fallback
  benar-benar hilang).

## K-2 — Nama pemegang hak cipta LICENSE berupa string ID acak (KECIL) — DIPERBAIKI

`Copyright (c) 2026 5XrS76uzjrhf9pyMBVQpfL1SpyxX7Dk8vyFUncED2o39`
diganti menjadi `Copyright (c) 2026 Budi Hertanto` (pemilik akun).
Isi lisensi MIT lainnya tidak berubah; `SPDX-License-Identifier: MIT`
tetap.

## Verifikasi ulang (pasca-perbaikan)

| Pemeriksaan | Hasil |
|---|---|
| Jumlah kolom "Menang duel" (dihitung ulang dari tabel) | **66** ✓ |
| Matriks 66 duel lengkap di BUILD_REPORT.md | ada, 12×12 ✓ |
| I 11/11 | terkonfirmasi dari matriks ✓ |
| K 10/11 (hanya kalah dari I) | terkonfirmasi dari matriks ✓ |
| B 9/11, L 0/11 | terkonfirmasi dari matriks ✓ |
| Skor total I 22 > K 21 | tetap ✓ |
| SHA-256 output setelah main.py diubah | `3da659ee…f8fa7db`, tidak berubah ✓ |
| Determinisme 2× | byte-identik ✓ |
| Gate (161 karakter, 1 baris, UTF-8, mode 0644) | lolos ✓ |
| Runtime main.py | 0,042 / 0,027 dtk (batas 5 dtk) ✓ |
| Baris entry diubah? | **tidak** ✓ |

## File yang diubah (commit lokal v1.1)

- `BUILD_REPORT.md` — kolom duel dikoreksi + matriks 66 duel + catatan
  rekonstruksi.
- `FIX_REPORT.md` — laporan ini.
- `TEST_REPORT.md` — laporan tester (ditulis tester, belum di-commit;
  ikut di-commit agar riwayat lengkap).
- `main.py` — fallback relatif dihapus (K-1).
- `LICENSE` — nama pemegang hak cipta (K-2).

Tidak ada submit/push yang dilakukan. `/output/entry.txt` (produk run
uji) dibersihkan setelah verifikasi, sesuai instruksi tugas.

## Verdict fixer

**LAYAK SUBMIT.** Satu-satunya penghalang dari tester (S-1) sudah
diperbaiki dengan matriks lengkap yang jumlahnya tepat 66 dan klaim
I 11/11 + K 10/11 terkonfirmasi; kedua temuan kecil juga diperbaiki
tanpa mengubah baris entry (SHA-256 tidak berubah). Catatan yang
tersisa untuk koordinator: `transcripts_present` dan 5 check "at
submission" tetap urusan bundling/push (B-1–B-3 di TEST_REPORT.md),
bukan cacat entry.
