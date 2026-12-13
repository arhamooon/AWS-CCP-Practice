# AWS Cloud Practitioner (CLF-C02) — Bank Soal & Latihan

Bank soal pilihan ganda + pembahasan Bahasa Indonesia, mengikuti 4 domain resmi CLF-C02.
Aplikasi satu file (`index.html`), berjalan offline langsung dari browser — tanpa backend, tanpa build step.

## Mulai cepat

| Mau… | Buka |
| --- | --- |
| **▶️ Main Quiz (langsung dari browser)** | [Buka Quiz](https://arhamooon.github.io/AWS-CCP-Practice/) |
| Jalankan lokal | Download/clone repo ini, lalu buka `index.html` di browser (cukup klik dua kali / `file://`) |
| Jalankan lokal via server | `python3 -m http.server` di folder repo, lalu buka `http://localhost:8000` |
| Edit / tambah soal permanen | Edit array `const BANK = [...]` di dalam `index.html`, lalu sinkronkan `Questions.json` (atau pakai tombol Export) |
| Tambah soal tanpa edit kode | Tombol **⬆ Import Soal JSON** di aplikasi |

> Link GitHub Pages di atas aktif setelah Pages diaktifkan sekali di repo:
> **Settings → Pages → Build and deployment → Source: Deploy from a branch → Branch: `main` / `(root)` → Save.**
> Setelah itu quiz bisa dimainkan langsung dari browser tanpa download.

## Format ujian CLF-C02

| Item | Keterangan |
| --- | --- |
| Jumlah soal | 65 |
| Waktu | 90 menit |
| Skor | 100–1000, lulus **700** |
| Tipe | pilihan tunggal + sesekali multi-select |
| Esai/PBQ | tidak ada |

Exam Mode **Semua Domain** mengambil 65 soal sesuai blueprint CLF-C02:
Domain 1 (Cloud Concepts) 16 soal · Domain 2 (Security & Compliance) 19 ·
Domain 3 (Cloud Technology & Services) 22 · Domain 4 (Billing, Pricing & Support) 8.
Exam per domain memakai timer proporsional: 90 menit × jumlah soal ÷ 65.

## Fitur `index.html`

- **Practice Mode**: feedback instan setelah klik "Cek Jawaban", ada pembahasan langsung. Jawaban yang sudah dicek terkunci dan feedback-nya tetap tampil saat pindah-pindah soal.
- **Exam Mode**: simulasi ujian asli sesuai blueprint, timer (90 menit untuk 65 soal, proporsional untuk per domain), skor akhir 100–1000, submit dengan konfirmasi bila masih ada soal ragu-ragu/kosong.
- **Pemilihan Domain**: filter soal berdasarkan Domain 1–4, Semua Domain, atau **↩ Soal Salah** (koleksi soal yang pernah salah/kosong; keluar dari koleksi setelah dijawab benar).
- **Pengacakan**: urutan soal dan urutan pilihan jawaban diacak setiap sesi, kunci jawaban menyesuaikan.
- **Multi-select**: pilihan dibatasi tepat sejumlah jawaban yang diminta, dengan petunjuk di layar.
- **Ragu-ragu**: tandai soal dengan bendera coklat untuk dikunjungi nanti.
- **Peta Soal**: grid nomor soal (bisa diakses keyboard) dengan warna berbeda (Sudah dijawab = Oranye, Ragu-ragu = Coklat, Kosong = Abu-abu).
- **Akurasi per Domain**: tampil di layar hasil dan di tab Statistik, untuk melihat domain terlemah.
- **Tema**: Light / Dark mode, pilihan tema tersimpan.
- **Import / Export JSON**: tambah soal milikmu sendiri lewat file JSON (tersimpan di browser), atau export seluruh bank soal.
- **Data tersimpan di `localStorage`**: riwayat sesi, statistik per domain, koleksi soal salah, soal hasil import, dan tema. Riwayat lama dari versi sebelumnya tetap terbaca. Riwayat bisa dihapus dari tab Statistik.

## Bank soal & `Questions.json`

- `index.html` menanam bank soal langsung di dalamnya (`const BANK = [...]`) supaya tetap bisa dibuka via `file://` tanpa server.
- `Questions.json` adalah salinan bank yang sama dalam format JSON murni — untuk diedit, dibagikan, atau diimpor kembali lewat tombol Import. Mengedit `Questions.json` saja **tidak** mengubah aplikasi; setelah mengedit, impor file-nya lewat aplikasi, atau salin isinya ke `const BANK` di `index.html`.
- ID soal: `D{domain}-{nomor}` untuk soal bawaan repo, `D{domain}-X{nomor}` untuk soal tambahan orisinal yang digabungkan pada pembaruan 2026-12-13, dan `IMP-...` untuk soal hasil import di browser.

## Cara Menambah Soal

Cara termudah: siapkan file JSON berisi array soal (format di bawah), lalu klik **⬆ Import Soal JSON** di aplikasi.
Soal yang duplikat atau formatnya tidak valid akan dilewati dengan penjelasan; sisanya tersimpan di browser dan langsung ikut teracak.

Untuk menambah permanen ke repo, tambahkan objek soal ke array `const BANK = [` di `index.html` dan ke `Questions.json`. Format:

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

### Catatan hak cipta

Hanya tambahkan/import soal yang kamu tulis sendiri atau yang kamu punya izin untuk menggunakannya.
Soal dari situs latihan pihak ketiga (misalnya Cyberani) adalah konten berhak cipta pemiliknya —
jangan menyalinnya ke repo publik ini tanpa izin. Tautan ke sumber belajar boleh, menyalin bank soalnya tidak.

## Changelog

### 2026-12-13 — Integrasi & perbaikan

- Bank soal dibersihkan: 145 entri → 103 soal unik repo (34 duplikat persis dan 8 nyaris-duplikat dihapus, termasuk soal Domain 1–3 yang tersalin dengan label Domain 4), lalu digabung 59 soal orisinal baru (6 dilewati karena nyaris sama dengan soal yang sudah ada). Total **162 soal**: Domain 1 = 32, Domain 2 = 49, Domain 3 = 54, Domain 4 = 27.
- Exam Semua Domain sekarang sesuai blueprint CLF-C02 (16/19/22/8), tanpa soal dobel dalam satu sesi; pilihan jawaban ikut diacak.
- Timer exam per domain proporsional; timer mulai tepat di 90:00 untuk 65 soal.
- Practice: status "sudah dicek" per soal persisten dan jawaban terkunci.
- Submit exam tidak lagi terblokir soal ragu-ragu — sekarang konfirmasi dengan rincian jumlah soal ragu-ragu/kosong.
- Multi-select dibatasi tepat sejumlah jawaban yang diminta.
- Baru: akurasi per domain (hasil + statistik), koleksi soal salah, hapus riwayat, tema tersimpan, import/export JSON.
- `Questions.json` disinkronkan dengan bank final; README diperbaiki (`Practice.html` → `index.html`, link quiz ke GitHub Pages).
