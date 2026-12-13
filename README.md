# Latihan Soal AWS untuk Pemula ☁️

Latihan soal **AWS Certified Cloud Practitioner (CLF-C02)** dengan pembahasan
Bahasa Indonesia — **gratis, tanpa daftar, tanpa install**, langsung dari HP
atau laptop.

## ▶️ [KLIK DI SINI UNTUK MULAI LATIHAN](https://arhamooon.github.io/AWS-CCP-Practice/)

## Cara pakai (30 detik)

1. Klik link besar di atas.
2. Klik tombol **Mulai Sesi**.
3. Pilih jawaban, baca pembahasannya. Selesai!

Tidak ada yang perlu diunduh atau didaftarkan untuk mulai.

## 📲 Pasang di HP (seperti aplikasi)

Supaya ada ikonnya di layar utama dan bisa dibuka **tanpa internet**:

| HP kamu | Caranya |
| --- | --- |
| **Android** (Chrome) | Buka [link quiz](https://arhamooon.github.io/AWS-CCP-Practice/) → ketuk menu **⋮** kanan atas → **Tambahkan ke layar utama** |
| **iPhone** (Safari) | Buka [link quiz](https://arhamooon.github.io/AWS-CCP-Practice/) → ketuk tombol **Share** → **Add to Home Screen** |
| **Laptop** (Chrome/Edge) | Buka [link quiz](https://arhamooon.github.io/AWS-CCP-Practice/) → klik ikon **install** di ujung kanan kolom alamat |

Di dalam quiz juga ada tombol **📲 Pasang di HP / Laptop** yang memandu langkahnya.
Setelah terpasang dan pernah dibuka sekali, quiz bisa dipakai offline.

## ⬇️ Download untuk dipakai offline

Kalau mau file-nya disimpan sendiri:

1. [Download ZIP-nya di sini](https://github.com/arhamooon/AWS-CCP-Practice/archive/refs/heads/main.zip)
2. Buka folder **Download**, lalu ekstrak/unzip file itu
   (Windows: klik kanan → **Extract All** · Mac: klik dua kali file ZIP-nya).
3. Buka folder hasil ekstrak, lalu **klik dua kali `index.html`**.
   Quiz langsung terbuka di browser, tanpa internet.

## Isi latihan

Total **162 soal** pilihan ganda, terbagi 4 topik (domain) ujian CLF-C02:

| Topik | Jumlah soal |
| --- | ---: |
| 1. Cloud Concepts (konsep dasar cloud) | 32 |
| 2. Security & Compliance (keamanan) | 49 |
| 3. Cloud Technology & Services (layanan AWS) | 54 |
| 4. Billing, Pricing & Support (biaya & dukungan) | 27 |

Ada dua mode:

- **Practice Mode** — santai, tanpa timer. Setiap jawaban langsung
  diberi tahu benar/salah plus pembahasannya. Cocok untuk belajar.
- **Exam Mode** — simulasi ujian asli: **65 soal, 90 menit**, skor 100–1000,
  **lulus kalau ≥ 700**. Campuran soalnya mengikuti ujian asli
  (16 + 19 + 22 + 8 dari keempat topik).

## Fitur

- 🔀 Soal dan pilihan jawaban **diacak** setiap sesi, jadi tidak hafal urutan.
- 💡 **Pembahasan** Bahasa Indonesia untuk setiap soal.
- ↩️ **Koleksi soal salah** — soal yang pernah salah dikumpulkan otomatis
  untuk dilatih lagi sampai bisa.
- 📊 **Statistik** — lihat topik mana yang masih lemah.
- 🌙 Mode **gelap/terang**.
- 📴 Bisa **offline** setelah dipasang di HP atau di-download.
- 🔗 Tombol **bagikan** untuk mengirim link quiz ke teman.

## Pertanyaan yang sering ditanyakan

**Perlu bayar?**
Tidak. Gratis sepenuhnya.

**Perlu buat akun / daftar?**
Tidak. Klik link, langsung latihan.

**Bisa di HP?**
Bisa. Buka link-nya di browser HP, atau pasang ke layar utama
seperti panduan di atas.

**Bisa tanpa internet?**
Bisa, setelah dipasang di layar utama atau setelah download versi ZIP.

**Hasil latihan saya tersimpan di mana?**
Di browser HP/laptop kamu sendiri. Tidak dikirim ke mana-mana,
dan tidak ada yang bisa melihatnya selain kamu.

**Ini soal ujian aslinya?**
Bukan. Ini soal latihan yang ditulis untuk belajar, mengikuti topik
resmi ujian CLF-C02 — bukan bocoran soal ujian.

---

## Untuk yang mau mengembangkan / kontribusi

Bagian di bawah ini untuk yang paham teknis. Pengguna biasa tidak perlu membacanya.

<details>
<summary><b>Menjalankan & deploy</b></summary>

Aplikasi satu file (`index.html`) + PWA (`manifest.webmanifest`, `sw.js`, ikon),
tanpa backend dan tanpa build step. Berjalan via `file://` (klik dua kali),
via server lokal (`python3 -m http.server`, lalu `http://localhost:8000`),
dan live di GitHub Pages: https://arhamooon.github.io/AWS-CCP-Practice/
Deploy otomatis lewat GitHub Actions (`.github/workflows/pages.yml`)
setiap push ke `main`; Source Pages = GitHub Actions.

</details>

<details>
<summary><b>Fitur teknis & penyimpanan data</b></summary>

- Practice Mode: feedback instan, jawaban terkunci setelah dicek,
  status per soal persisten lintas navigasi/flag.
- Exam Mode: blueprint CLF-C02 (16/19/22/8), timer 90 menit untuk 65 soal,
  proporsional untuk exam per domain, submit dengan konfirmasi bila ada
  soal ragu-ragu/kosong, skor 100–1000 (lulus ≥ 700).
- Pilihan jawaban diacak dengan remapping kunci; multi-select dibatasi
  tepat sejumlah jawaban yang diminta.
- Peta soal keyboard-accessible; akurasi per domain di hasil & statistik.
- PWA: installable, service worker cache-first untuk aset same-origin,
  offline setelah kunjungan pertama (hanya http/https, tidak mengganggu `file://`).
- Data di `localStorage`: riwayat sesi, statistik domain, koleksi soal salah,
  soal import, tema. Riwayat versi lama tetap terbaca; bisa dihapus dari tab Statistik.

</details>

<details>
<summary><b>Bank soal & Questions.json</b></summary>

- `index.html` menanam bank soal langsung di dalamnya (`const BANK = [...]`)
  supaya tetap bisa dibuka via `file://` tanpa server.
- `Questions.json` adalah salinan bank yang sama dalam JSON murni — untuk
  diedit, dibagikan, atau diimpor kembali. Mengedit `Questions.json` saja
  **tidak** mengubah aplikasi; impor file-nya lewat aplikasi, atau salin
  isinya ke `const BANK` di `index.html`.
- Total 162 soal: Domain 1 = 32, Domain 2 = 49, Domain 3 = 54, Domain 4 = 27.
- ID soal: `D{domain}-{nomor}` soal bawaan repo, `D{domain}-X{nomor}` soal
  tambahan orisinal (2026-12-13), `IMP-...` soal hasil import di browser.

</details>

<details>
<summary><b>Menambah soal (import JSON / permanen)</b></summary>

Termudah: siapkan file JSON berisi array soal, klik **⬆ Import Soal JSON**
di aplikasi. Soal duplikat/format tidak valid dilewati dengan penjelasan;
sisanya tersimpan di browser dan langsung ikut teracak.

Untuk permanen ke repo, tambahkan objek soal ke `const BANK = [` di
`index.html` dan ke `Questions.json`. Format:

```javascript
{
  id: "D1-20",
  domain: 1,                    // 1-4
  objective: "1.1",
  type: "single-choice",        // atau "multi-select"
  question: "Teks pertanyaan...",
  options: [
    { key: "A", text: "Opsi A" },
    { key: "B", text: "Opsi B" },
    { key: "C", text: "Opsi C" },
    { key: "D", text: "Opsi D" }
  ],
  answer: ["C"],                // array, bisa lebih dari 1 untuk multi-select
  explanation: "Pembahasan..."
}
```

</details>

<details>
<summary><b>Struktur file</b></summary>

| File | Isi |
| --- | --- |
| `index.html` | Aplikasi quiz (satu file, termasuk bank soal) |
| `Questions.json` | Salinan bank soal dalam JSON |
| `manifest.webmanifest`, `sw.js`, `icon*.png`, `icon.svg`, `apple-touch-icon.png` | PWA: pasang di layar utama + offline |
| `.github/workflows/pages.yml` | Deploy otomatis ke GitHub Pages |
| `README.md` | Halaman ini |

</details>

<details>
<summary><b>Catatan hak cipta</b></summary>

Hanya tambahkan/import soal yang kamu tulis sendiri atau yang kamu punya
izin untuk menggunakannya. Soal dari situs latihan pihak ketiga adalah
konten berhak cipta pemiliknya — jangan menyalinnya ke repo publik ini
tanpa izin. Tautan ke sumber belajar boleh, menyalin bank soalnya tidak.

</details>

<details>
<summary><b>Changelog</b></summary>

- **2026-12-13 — Mudah dipakai untuk semua orang:** PWA (pasang di layar
  utama + offline), tombol pasang/download offline/bagikan di aplikasi,
  README ditulis ulang untuk pembaca non-IT.
- **2026-12-13 — Integrasi & perbaikan:** bank soal dibersihkan
  (145 entri → 103 unik, +59 soal orisinal = 162), exam sesuai blueprint,
  pilihan diacak, koleksi soal salah, akurasi per domain, import/export JSON,
  deploy GitHub Pages via Actions.

</details>
