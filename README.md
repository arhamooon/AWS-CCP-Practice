# AWS Cloud Practitioner (CLF-C02) — Bank Soal & Latihan

Bank soal pilihan ganda + pembahasan Bahasa Indonesia, mengikuti 4 domain resmi CLF-C02.

## Mulai cepat

| Mau… | Buka |
|---|---|
| **▶️ Main Quiz (langsung dari browser)** | [Buka Quiz](https://github.com/arhamooon/AWS-CCP-Practice/blob/main/index.html) |
| Edit / tambah soal | Edit array `const BANK = [...]` di dalam `index.html` |

## Format ujian CLF-C02

| Item | Keterangan |
|---|---|
| Jumlah soal | 65 |
| Waktu | 90 menit |
| Skor | 100–1000, lulus **700** |
| Tipe | pilihan tunggal + sesekali multi-select |
| Esai/PBQ | tidak ada |

## Fitur `Practice.html`

- **Practice Mode**: Feedback instan setelah klik "Cek Jawaban", ada pembahasan langsung.
- **Exam Mode**: Simulasi ujian asli, timer 90 menit, skor akhir 100–1000.
- **Pemilihan Domain**: Filter soal berdasarkan Domain 1–4, atau Semua Domain.
- **Ragu-ragu**: Tandai soal dengan bendera coklat untuk dikunjungi nanti.
- **Peta Soal**: Grid nomor soal dengan warna berbeda (Sudah dijawab = Oranye, Ragu-ragu = Coklat, Kosong = Abu-abu).
- **Tema**: Light / Dark mode.
- **Data tersimpan di `localStorage`**: Riwayat sesi dan progres tersimpan otomatis di browser.

## Cara Menambah Soal

Buka `Practice.html` dengan teks editor (VS Code, Notepad++, dll), cari `const BANK = [`, dan tambahkan objek soal baru di dalam array. Format:

```javascript
{
  id: "D1-20",
  domain: 1,
  objective: "1.1",
  type: "single-choice",   // atau "multi-select"
  question: "Teks pertanyaan...",
  options: [
    { key: "A", text: "Opsi A" },
    { key: "B", text: "Opsi B" },
    { key: "C", text: "Opsi C" },
    { key: "D", text: "Opsi D" }
  ],
  answer: ["C"],           // array, bisa lebih dari 1 untuk multi-select
  explanation: "Pembahasan..."
}
