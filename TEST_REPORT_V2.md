# TEST REPORT v2 — Defend Your Weirdest Food Combo in One Line (kandidat H)

- **Bounty:** `u-azazex-defend-your-weirdest-food-combo-in-one-line-410dd870`
  ($5, top 10 split; final R3 1 Des 2026 19:20 WIB)
- **Peran:** TESTER independen. `main.py` TIDAK diubah, tidak ada push/bundle/submit.
- **Tanggal uji:** 1 Des 2026 ~15:45 WIB.
- **Sumber yang dibaca penuh:** `REVISION_REPORT.md` (v2),
  `~/workspace/makefun/judge-briefs.md` §27, `main.py` (v1).
- **Kandidat yang diuji (H):**

  > My roommate dropped vanilla ice cream into instant noodles at 1 a.m. and said, "The broth is too loud; the cream turns it down." He finished it — and now our freezer holds a tub labelled NOODLES.

## 1. Verifikasi string H — LULUS

Dihitung dengan `len()` Python langsung dari teks tabel REVISION_REPORT.md
(baris `| **H** |`, setelah strip marker bold) dan dari blockquote §4 —
keduanya identik karakter demi karakter, dan sama dengan string di tugas uji.

| Pemeriksaan | Hasil |
|---|---|
| Panjang `len()` | **195 karakter** — klaim builder 195 BENAR |
| Byte UTF-8 | **197 byte** (1 em dash "—" = 3 byte; klaim 197 BENAR) |
| Gate 1–199 karakter | LULUS (sisa headroom 4 karakter) |
| Satu baris | LULUS — tidak ada `\n` di dalam string |
| Trailing newline | Tidak ada |
| Tanda kutip ganda | 2 buah, seimbang |
| Karakter non-ASCII | Hanya em dash "—" (U+2014), terhitung 1 karakter / 3 byte — benar |
| Karakter aneh lain | Tidak ada |

## 2. Verifikasi main.py masih v1 — LULUS

- `python3 main.py` dijalankan **2×** (1 Des 2026 ~15:45 WIB).
- Kedua run: `wrote 161 chars`, SHA-256
  `3da659ee055590e8558982ac16b83d7f91ac4b46af22baac0284a4226f8fa7db`
  — **cocok dengan SHA v1 yang diklaim**.
- `cmp` run 1 vs run 2: **byte-identik**.
- String v1 dibaca langsung dari `main.py` (`LINE`): 161 karakter / 163 byte
  (em dash 3 byte), cocok dengan klaim laporan v1.
- **Tidak ada temuan KRITIS. `main.py` masih v1; pengujian boleh lanjut.**

## 3. Verifikasi aritmetika REVISION_REPORT.md — LULUS SEMUA

### 3.1 Jumlah kemenangan duel
- Jumlah kolom "Menang duel": 10+3+4+8+1+6+7+11+9+0+5+2 = **66 = C(12,2), tepat.**

### 3.2 Matriks duel — dihitung ulang penuh (66/66), bukan hanya spot-check
Aturan duel diformalkan ulang dari laporan (kriteria pertama yang berbeda
memutuskan, kecuali kriteria belakangan berbeda LEBIH BESAR dan menguntungkan
pihak lawan) dan diterapkan ke tabel skor k1–k5 untuk semua 66 pasangan,
termasuk simetri matriks (sel baris X/kolom Y harus sama dengan sel baris
Y/kolom X). Hasil: **0 sel tidak cocok; kemenangan terhitung ulang identik
dengan klaim** (A 10, B 3, C 4, D 8, E 1, F 6, G 7, H 11, I 9, J 0, K 5, L 2).

Spot-check bernama (6 sel, semua cocok dengan matriks + aturan):
- **H vs A → H (k2):** k1 seri 5–5; k2 5 vs 4 memutuskan. Benar.
- **H vs I → H (k1):** k1 5 vs 4 memutuskan sebelum k2. Benar.
- **H vs K → H (k2):** k1 seri 5–5; k2 5 vs 3 memutuskan. Benar.
- **D vs K → D (k2, klausul pengecualian):** K menang k1 selisih 1 (5 vs 4),
  dibalik D k2 selisih 2 (5 vs 3). Benar.
- **F vs K → F (k3, klausul pengecualian):** K menang k1 selisih 1, dibalik
  F k3 selisih 2 (5 vs 3). Benar.
- **A vs I → A (k1):** I unggul k2 (5 vs 4) dan k3 (5 vs 4), masing-masing
  selisih 1 — tidak lebih besar dari selisih k1, jadi tidak membalik. Benar.
- **I vs D → I (k3):** k1/k2 seri; k3 5 vs 4 memutuskan. Benar (sel ke-7,
  bonus).

Keempat duel klausul pengecualian yang diklaim laporan (D vs K, F vs K,
G vs K, I vs K) semuanya terkonfirmasi oleh hitung ulang; tidak ada duel
pengecualian kelima yang terlewat.

### 3.3 Duel H vs v1
- Skor H (5,5,5,5,4) vs v1 (5,4,5,4,4) → selisih **[0, +1, 0, +1, 0]**.
  **Klaim laporan BENAR.** Penentu k2; k4 memperkuat tapi tidak diperlukan.
- Klaim A vs v1 juga dicek: selisih A−v1 = [0, 0, −1, +1, 0] → v1 menang k3
  (5 vs 4), keunggulan k4 A selisih 1 tidak membalik. **Benar — A memang
  kalah dari v1, hanya H yang mengalahkan v1.**

### 3.4 Panjang 12 kandidat — dihitung ulang dari teks tabel
`len()` Python langsung dari kolom "Baris" tiap baris tabel (bukan dari
ketikan ulang): **12/12 cocok dengan panjang yang diklaim** (A 190, B 198,
C 193, D 187, E 192, F 193, G 196, H 195, I 180, J 191, K 180, L 197).
Semua dalam gate 1–199. Catatan: L 197 karakter = 199 byte — byte tidak
relevan untuk gate (gate menghitung karakter), jadi bukan masalah.

### 3.5 Total skor
Total per kandidat terhitung ulang: A 22, B 18, C 19, D 21, E 18, F 20,
G 21, H 24, I 22, J 16, K 20, L 18 — semua cocok dengan tabel laporan.

## 4. Penilaian kualitas H vs kriteria §27 (jujur)

| Kriteria | Verdict | Alasan satu baris |
|---|---|---|
| k1 — membela kombinasi aneh | **LULUS** | Mi instan + es krim vanila sungguh aneh (tiga langkah dari yang dikenal), keduanya disebut, alasan diberikan ("broth too loud; cream turns it down"). |
| k2 — persuasi konkret | **LULUS (dengan catatan)** | Dua sumbu nyata — panas/dingin DAN asin/krim — yang tidak bisa ditebak dari nama kombinasi; tapi mekanismenya disampaikan sebagai metafora satu baris, bukan sensasi yang digambarkan (lihat temuan SEDANG-1). |
| k3 — wit | **LULUS** | "The broth is too loud" (personifikasi kaldu sebagai suara) + punchline kedua "a tub labelled NOODLES". |
| k4 — orisinalitas | **LULUS** | Pasangan mi instan + es krim vanila yang dibela praktis belum pernah muncul; es krim rasa ramen (novelty) adalah produk, bukan pasangan yang dibela seperti ini. |
| k5 — craft | **LULUS (4/5)** | Satu kalimat ketat, tanpa daftar bahan telanjang; klausa pertama sedikit padat karena menyebut kombinasi lengkap di awal. |

### Pemeriksaan larangan
- **3 contoh terlarang RULES.txt:** TIDAK dipakai (tidak ada pickles in a
  milkshake, ketchup on scrambled eggs, cereal with orange juice).
- **Kombinasi v1 (A–L):** TIDAK dipakai ulang — mi instan + es krim vanila
  bukan salah satu dari 12 kombinasi v1 (termasuk bukan "hot sauce + ice
  cream" v1; es krim vanila dipakai ulang sebagai bahan, kombinasinya baru).
- **Pola pemenang:** 1 detail terukur ("1 a.m." — tipis, hanya waktu),
  1 adegan spesifik + kutipan manusia, 1 twist akhir (freezer bertub
  berlabel NOODLES). Mekanisme TIDAK diumumkan di klausa pertama
  (setup → reveal) — lulus.

### Risiko "shock value" — penilaian jujur
**H lebih banyak pembelaan daripada shock, tapi marginnya tipis.**
Yang membuat H bukan sekadar shock: mekanismenya nyata dan mengikuti prinsip
kuliner yang dikenal — lemak/krim meredam asin dan pedas kaldu, dingin
meredam panas (sebanding dengan krim asam di sup pedas). Kutipannya memberi
*alasan*, bukan sekadar "ini aneh lol". Bukti perilaku memperkuatnya:
roommate *menghabiskan* mi itu dan freezer kini menyimpan tub berlabel
NOODLES — perilaku berulang, bukan tantangan sekali coba. Itu struktur
pembelaan, bukan struktur stunt.

Tapi dua hal membuat pembacaan "shock value" tetap masuk akal bagi juri:
(1) seluruh mekanisme dikemas dalam satu metafora ("turns it down") tanpa
satu pun detail sensorik — tidak ada tekstur (mi jadi lembek? krim meleleh
jadi kuah?), tidak ada rasa yang dinamai selain "loud"; (2) narator tidak
pernah mencicipi sendiri — seluruh persuasi adalah ucapan orang lain +
perilaku yang diamati (lihat temuan KECIL-1). Bila juri membaca H sebagai
stunt, k2 runtuh dan H kalah — dan tidak ada jaring pengaman di baris ini.

## 5. Temuan

### KRITIS
- (Tidak ada.)

### SEDANG
- **SEDANG-1 — Mekanisme k2 hanya metafora, tanpa bukti sensorik.**
  "The broth is too loud; the cream turns it down" adalah personifikasi
  yang cerdas, tapi tidak pernah menjelaskan *apa yang terjadi di mulut*:
  tidak ada tekstur, tidak ada perubahan rasa yang dinamai, tidak ada
  kontras yang dirasakan narator. Bandingkan I ("The acid cuts the cream;
  the cream tames the acid") yang menamai kedua arah kontras secara
  eksplisit. Risiko: juri yang membaca H sebagai shock value demi shock
  (brief §27 menegaskan itu "tidak dihitung") akan menjatuhkan k2 — dan
  k2 adalah satu-satunya kriteria penentu kemenangan H atas v1. Dampak
  terbatas karena k1/k4 H tetap kuat, tapi kemenangan atas v1 bergantung
  penuh pada k2 ini.

### KECIL
- **KECIL-1 — Narator tidak pernah mencicipi.** Seluruh pembelaan adalah
  laporan tangan kedua: roommate yang berkata, menghabiskan, dan menyimpan
  tub. v1 lebih kuat di titik ini (sepupu mencicipi "Again," — dan narator
  hadir dalam adegan yang sama). Melemahkan k2 secara halus: pembaca
  diminta percaya pada selera orang lain, bukan pada pengalaman narator.
- **KECIL-2 — Headroom gate hanya 4 karakter (195/199).** Bukan masalah
  untuk H apa adanya, tapi revisi apa pun sesudah ini hampir pasti
  menabrak gate — H harus dipakai persis seperti ini atau tidak sama sekali.
- **KECIL-3 — Detail terukur tipis.** Satu-satunya angka adalah "1 a.m."
  (waktu); tidak ada kuantitas (berapa mangkuk, berapa menit). Twist akhir
  menutupinya sebagian, tapi pola pemenang biasanya membawa angka yang
  lebih substantif (bandingkan B "nine times", C "two bowls").

### Catatan metodologis (bukan temuan terhadap H)
- Instrumen yang menilai H 24/25 dan 11/11 adalah instrumen internal yang
  sama yang menilai v1 22/25 dan 11/11 — lalu juri asli menaruh v1 di
  45,0% (R2 #1.088/2.943). Sweep internal 11/11 H **tidak boleh** dibaca
  sebagai prediksi rank; ia hanya berarti H adalah kandidat terbaik dari
  12 draf ini menurut kriteria brief. Sim-judge dengan referensi eksternal
  kuat tetap wajib sebelum penggantian v1 — sesuai rekomendasi laporan
  revisi §7 dan pelajaran RMH/Physics/Lullock.

## 6. Verdict

### LAYAK SUBMIT — sebagai penantang v1, untuk sim-judge (bukan pengganti langsung v1)

- H lulus gate (195 karakter, 197 byte, satu baris), lulus k1–k5 dengan
  catatan, tidak memakai contoh terlarang atau kombinasi v1, dan
  aritmetika laporan revisi terverifikasi penuh (66 duel, 12 panjang,
  selisih H vs v1 [0,+1,0,+1,0]).
- H menyerang kelemahan v1 yang terdiagnosis (k4 kombinasi yang sungguh
  belum dikenal; k2 dua sumbu) — bukan sekadar varian v1.
- **Syarat:** keputusan ganti v1 → H hanya sesudah sim-judge H vs v1 +
  referensi eksternal kuat; bila sim-judge menilai H "shock value" atau
  tidak lebih baik dari v1, **v1 tetap** (A bukan cadangan — A kalah dari
  v1 langsung di k3, terverifikasi §3.3).
- Risiko utama yang harus diuji sim-judge: SEDANG-1 (apakah juri membaca
  "turns it down" sebagai mekanisme nyata atau sebagai quip stunt).
