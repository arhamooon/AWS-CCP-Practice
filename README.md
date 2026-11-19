# AWS Cloud Practitioner (CLF-C02) — Bank Soal & Latihan

300 soal pilihan ganda + pembahasan Bahasa Indonesia, mengikuti 4 domain resmi CLF-C02.

## Mulai cepat
| Mau… | Buka |
|---|---|
| Latihan interaktif | `dist/quiz.html` — klik dua kali, jalan offline |
| Baca semua soal | `dist/bank-lengkap.md` |
| Edit/tambah soal | `bank-soal/` |

## Format ujian CLF-C02
| Item | Keterangan |
|---|---|
| Jumlah soal | 65 |
| Waktu | 90 menit |
| Skor | 100–1000, lulus **700** |
| Tipe | pilihan tunggal + sesekali multi-select |
| Esai/PBQ | tidak ada |

## Isi bank soal
| Domain | Bobot | Target soal |
|---|---|---|
| 1 Cloud Concepts | 24% | 72 |
| 2 Security & Compliance | 30% | 90 |
| 3 Cloud Technology & Services | 34% | 102 |
| 4 Billing, Pricing & Support | 12% | 36 |
| **Total** | | **300** |

## Build ulang
```bash
python tools/parse_bank.py
python tools/build_html.py
python tools/build_md.py
