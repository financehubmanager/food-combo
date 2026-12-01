# TEST REPORT — Defend Your Weirdest Food Combo in One Line

- **Repo diuji:** `~/workspace/makefun/food-combo/`, commit lokal `4c50e1b`
  ("food-combo v1: Hot sauce on vanilla ice cream")
- **Tester:** independen (bukan builder). Tanggal uji: 1 Des 2026, ~07:25 WIB.
- **Baris yang diuji:**
  > Hot sauce on vanilla ice cream: the cold numbs, the heat arrives late like a punchline — my cousin laughed, took a spoonful, and whispered, "Again," at 1:13 a.m.
- **VERDICT: TIDAK LAYAK SUBMIT (sementara) — 1 temuan SEDANG** (ketidakkonsistenan
  aritmetika tabel duel di BUILD_REPORT.md; lihat temuan S-1). Entry itu sendiri
  lolos semua gate teknis; perbaikan yang diminta hanya pada laporan, bukan pada
  baris entry. Setelah S-1 diperbaiki dan diverifikasi ulang, verdict menjadi
  LAYAK SUBMIT tanpa perubahan lain.

## 1. Determinisme

- `python3 main.py` dijalankan 2× dari repo (dengan `/output` disiapkan):
  - Run 1: `wrote 161 chars to /output/entry.txt`, runtime **0,043 dtk**,
    SHA-256 `3da659ee055590e8558982ac16b83d7f91ac4b46af22baac0284a4226f8fa7db`
  - Run 2: runtime **0,027 dtk**,
    SHA-256 `3da659ee055590e8558982ac16b83d7f91ac4b46af22baac0284a4226f8fa7db`
  - `cmp` run 1 vs run 2: **byte-identik OK**.
- SHA-256 cocok persis dengan klaim builder (`3da659ee…f8fa7db`). Runtime jauh
  di bawah batas 5 detik. **LULUS.**

## 2. Gate (`/output/entry.txt` hasil run)

- UTF-8 valid: ya (decode `utf-8` sukses).
- Panjang: **161 karakter** (`len()` Python), **163 byte** (em dash "—" = 3 byte).
  Dalam gate 1–199 karakter. **LULUS.**
- Bukan hanya whitespace: ya, ada konten. **LULUS.**
- Satu baris: **0 newline di dalam konten**, `splitlines()` = 1 baris.
  **Tidak ada trailing newline** — file berakhir tepat di `...at 1:13 a.m.`
  (tanpa `\n` akhir). Jadi tidak ada ambiguitas penghitungan karakter:
  161 karakter adalah isi file seluruhnya. **LULUS, tanpa catatan.**
- Mode file: **0644** (`stat`: `644 163`). chmod hanya pada file, bukan
  direktori `/output`. **LULUS.**

## 3. `main.py` (dibaca penuh)

- String literal baris entry di kode (`LINE = (...)`); tidak ada baca file di
  luar repo, tidak ada network, tidak ada `random`/`time`/`datetime`.
  Satu-satunya impor: `import os`. **LULUS.**
- Menulis hanya ke `/output/entry.txt` (jalur utama). Ada jalur fallback
  `output/entry.txt` relatif yang hanya dipakai bila `/output` tidak bisa
  ditulis (blok `except OSError`) — lihat catatan kecil K-1.
- Ditulis mode `0644` via `os.chmod(path, 0o644)` pada file yang ditulis.
  **LULUS.**

## 4. Verifikasi klaim BUILD_REPORT.md

### Panjang kandidat (dihitung ulang dari teks tabel)

| ID | Klaim | Hitung ulang | Hasil |
|----|-------|--------------|-------|
| A | 148 | 148 | OK |
| B | 183 | 183 | OK |
| C | 158 | 158 | OK |
| D | 175 | 175 | OK |
| E | 156 | 156 | OK |
| F | 184 | 184 | OK |
| G | 149 | 149 | OK |
| H | 177 | 177 | OK |
| I | 161 | 161 (cek langsung, 163 byte) | OK |
| J | 168 | 168 | OK |
| K | 174 | 174 | OK |
| L | 180 | 180 | OK |

12 kandidat ada semua; semua panjang cocok. **LULUS.**

### Jumlah skor k1–k5 per kandidat

Semua total cocok dengan penjumlahan skornya (A 17, B 20, C 18, D 19, E 19,
F 19, G 17, H 19, I 22, J 17, K 21, L 15). **LULUS.**

### Kolom "Menang duel" — TIDAK COCOK (temuan S-1)

- Klaim kolom: A 4, B 9, C 5, D 7, E 6, F 7, G 3, H 5, **I 11**, J 3,
  **K 10**, L 0.
- Jumlah kolom = **70 kemenangan**.
- Round-robin 12 kandidat = C(12,2) = **66 duel**, tiap duel tepat 1 pemenang,
  jadi jumlah kemenangan wajib **66**, bukan 70.
- Selisih **+4**: minimal 4 kemenangan di kolom itu overstated (tidak bisa
  ditentukan yang mana tanpa matriks duel lengkap — matriks tidak ada di
  laporan). Klaim individual I 11/11 dan K 10/11 masing-masing masih mungkin
  (di bawah maksimum 11), tetapi tidak semuanya bisa benar bersamaan dengan
  sisa kolom apa adanya. **GAGAL — lihat S-1.**

## 5. Kualitas baris vs kriteria juri berurut (RULES.txt)

Kriteria diambil dari brief juri di RULES.txt ("Weigh them on these, most
important first", 1–5). Penilaian jujur per kriteria:

| Kriteria | Penilaian | Alasan (satu baris) |
|----------|-----------|---------------------|
| k1 — membela kombinasi aneh (sebut makanan + kenapa cocok) | **LULUS** | Saus pedas + es krim vanila sungguh aneh (bukan hidangan klasik), keduanya disebut, alasan kebersamaan ada (dingin dulu, panas menyusul). |
| k2 — persuasi konkret (tekstur/suhu/kontras/memori) | **LULUS** | Urutan sensasi suhu eksplisit dan bisa dibayangkan ("the cold numbs, the heat arrives late") — mekanisme, bukan sekadar klaim "enak". |
| k3 — wit | **LULUS** | "Like a punchline" membingkai panas yang telat sebagai lelucon; "Again," pada 1:13 a.m. adalah punchline kedua dari manusia, bukan narator. |
| k4 — orisinalitas kombinasi + sudut | **LULUS (dengan catatan)** | Kombinasi + sudut "panas datang terlambat seperti punchline" segar; catatan jujur: panas-pedas + dingin/manis bukan tak dikenal sama sekali (es krim cabai, Tajín pada es buah), jadi orisinalitasnya kuat tapi bukan tak tertandingi. |
| k5 — craft (satu kalimat ketat, tanpa kata terbuang) | **LULUS** | Satu kalimat, 161 karakter, setiap klausa bekerja (mekanisme → adegan → twist); bukan daftar bahan telanjang. |

- Tiga contoh terlarang di RULES.txt (pickles in a milkshake, ketchup on
  scrambled eggs, cereal with orange juice) **tidak dipakai**. **LULUS.**
- Pola pemenang dari lessons-learned (detail terukur + adegan berkutipan +
  twist akhir) ketiganya hadir: "1:13 a.m.", sepupu berbisik "Again,",
  skeptis yang meminta lagi. **LULUS.**

## 6. Repo

- `LICENSE`: ada, MIT, lolos `license_osi` di kit check (SPDX-License-Identifier:
  MIT). Catatan kecil K-2: nama pemegang hak cipta berupa string ID acak
  (`5XrS76uzj…`) hasil salinan dari repo tetangga — kit tetap lolos, kosmetik.
- `README.md`: menjelaskan judul, baris, dan cara menjalankan
  (`python3 main.py` → `/output/entry.txt`). **LULUS.**
- File tidak perlu: tidak ada. Isi repo: `main.py`, `README.md`, `LICENSE`,
  `BUILD_REPORT.md`, `.git` (+ `TEST_REPORT.md` ini, ditulis tester atas
  perintah tugas). `git status` bersih sebelum penulisan laporan ini.
- `/output/entry.txt` adalah produk sah dari run `main.py` (yang dibaca gate),
  bukan file uji liar — dibiarkan di tempatnya. Salinan verifikasi run 1 ada
  di `/tmp/food-run1.txt` (ephemeral, akan hilang sendiri).

## 7. Kit check (`node cli/makefun.mjs check --repo … --worktree`)

Jalan penuh (exit 1 karena 1 item gagal — lihat di bawah). Hasil:

- **pass (4):** `competition_open` (kompetisi buka s.d. 2026-12-01T12:20:00Z),
  `snapshot` (4 file, 13.285 byte, dalam caps intake),
  `license_osi` (MIT), `entrypoint` (main.py → python3.13, diterima).
- **skip (14):** `strategy_note` (tidak diminta bounty ini),
  `committed_secret` (tanpa --dotenv), semua check transkrip
  (`transcripts_recorded`, `thinking_*`, dst. — tidak ada sesi untuk dibaca).
- **FAIL (1): `transcripts_present`** — tidak ada transkrip yang diunggah.
  Ini item submit-time yang ditangani koordinator saat bundling (bukan cacat
  entry); check lokal tidak bisa meloloskan ini tanpa bundle transkrip.
- **at submission (5):** `repo_public`, `repo_owner`, `repo_created_after_open`,
  `commit_in_repo`, `duplicate_snapshot` — semuanya urusan push/submit oleh
  koordinator (repo belum publik, commit belum di-push).
- Catatan: check dijalankan pada worktree, bukan commit `4c50e1b`
  (worktree hash `3ee3f879b2b7`); koordinator menjalankan ulang check setelah
  push. Tidak ada submit/push yang dilakukan tester.

## Temuan

### SEDANG (1)

- **S-1 — Kolom "Menang duel" BUILD_REPORT.md jumlahnya 70, bukan 66.**
  Round-robin 12 kandidat = 66 duel, tiap duel 1 pemenang → total kemenangan
  wajib 66. Kolom yang tercantum (4+9+5+7+6+7+3+5+11+3+10+0) = 70.
  Akibat: klaim "I menang 11/11; K 10/11" tidak bisa dipercaya bersamaan
  dengan sisa kolom apa adanya; bukti seleksi baris I cacat aritmetika
  (pilihan barisnya sendiri tetap didukung skor total I 22 > K 21, tetapi
  bukti duelnya salah).
  **Perbaikan (fixer, tanpa mengubah baris entry):** koreksi kolom
  "Menang duel" hingga jumlahnya tepat 66, ATAU lampirkan matriks 66 duel
  (pemenang tiap pasangan) sehingga angka-angkanya bisa dicek; lalu
  verifikasi ulang klaim I 11/11 dan K 10/11. Tester tidak memperbaiki
  sendiri karena tidak bisa menentukan 4 kemenangan mana yang salah tanpa
  matriks aslinya.

### KECIL (2)

- **K-1 — Jalur fallback di `main.py`:** bila `/output` tidak bisa ditulis,
  program menulis ke `output/entry.txt` relatif. Perilaku normal tidak
  terpengaruh (deterministik, terverifikasi); hanya dicatat.
- **K-2 — LICENSE:** nama pemegang hak cipta berupa string ID acak hasil
  salinan repo tetangga. Kit check lolos; kosmetik, boleh diganti nama bila
  fixer sempat.

### Batasan (bukan temuan)

- **B-1 — `transcripts_present` gagal di kit check** karena belum ada bundle
  transkrip; ini ditangani koordinator saat submit (bukan cacat entry).
- **B-2 — 5 check "at submission"** (repo publik, owner, repo dibuat setelah
  opening, commit ter-push, duplikat snapshot) hanya bisa lolos saat
  push/submit oleh koordinator.
- **B-3 — Check dijalankan pada worktree**, bukan pada commit `4c50e1b`
  (TEST_REPORT.md ini menambah 1 file worktree); check diulang koordinator
  setelah push.

## Verdict

**TIDAK LAYAK SUBMIT (sementara) — 1 SEDANG (S-1), 0 KRITIS, 2 KECIL.**

Entry teknisnya bersih: deterministik byte-identik (SHA-256 cocok klaim),
gate lolos (161 karakter, 1 baris, tanpa trailing newline, mode 0644),
`main.py` bersih, semua panjang kandidat dan total skor terverifikasi, dan
penilaian kualitas jujur per k1–k5 semuanya LULUS. Satu-satunya penghalang
adalah aritmetika tabel duel di BUILD_REPORT.md (70 vs 66). Setelah fixer
mengoreksi tabel/matriks duel dan klaim I 11/11 terverifikasi ulang, verdict
menjadi LAYAK SUBMIT tanpa perubahan lain pada entry.
