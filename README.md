# Praktikum Teori Graf

Kelompok 9\
Kelas Teori Graf (B)
| Nama | NRP |
| ---- | --- |
| Amanda Putri C. | 5025251104 |
| Gita Renada | 5025251105 |
| Faizaturrahmah Baity | 5025251112 |

## Soal 1: Largest Monotonically Increasing Subsequence

## Soal 2: Knight's Tour 8x8
Kuda mulai dari kotak sembarang dan mengunjungi semua 64 kotak papan catur tepat satu kali, dengan dua versi:
- **Open tour (2a):** kuda boleh mengakhiri perjalanan di kotak mana saja. Algoritma yang dipakai adalah backtracking dengan heuristik Warnsdorff.
- **Closed tour (2b):** kuda harus mengakhiri perjalanan di attacking square sehingga rute membentuk siklus tertutup. Algoritma yang dipakai adalah [...]

### File
- `visualization.py`: fungsi bersama (gerakan kuda, notasi catur, visualisasi rute)
- `open_tour.py`: program utama nomor 2a, berisi solver open tour
- `closed_tour.py`: program utama nomor 2b, berisi solver closed tour

### Persiapan
```
pip install matplotlib
```

### Langkah Menjalankan (Open Tour)
```
python open_tour.py                    # memulai dari a8
python open_tour.py --start e4         # memulai dari kotak tertentu dengan notasi catur
python open_tour.py --start 3,4        # memulai dari baris 3, kolom 4 (indeks 0-7)
python open_tour.py --random           # memulai dari kotak acak
python open_tour.py --save [nama].png  # menyimpan gambar visualisasi rute ke file
```

### Langkah Menjalankan (Closed Tour)
[...]

### Output
- Urutan langkah dalam notasi catur (contoh: `e4 -> f2 -> h1 -> ...`)
- Papan 8x8 berisi nomor langkah di terminal
- Gambar rute: garis biru menunjukkan jalur kuda, titik hijau adalah kotak awal, titik merah adalah kotak akhir