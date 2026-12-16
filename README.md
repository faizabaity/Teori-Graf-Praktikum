# Praktikum Teori Graf

Kelompok 9\
Kelas Teori Graf (B)

| Nama | NRP |
| ---- | --- |
| Amanda Putri C. | 5025251104 |
| Gita Renada | 5025251105 |
| Faizaturrahmah Baity | 5025251112 |

## Soal 1: Largest Monotonically Increasing Subsequence

Mencari *Largest Monotonically Increasing Subsequence* (LMIS) dari suatu urutan bilangan menggunakan konstruksi **pohon (tree)** dan penelusuran **Depth-First Search (DFS)**. Secara default menyelesaikan urutan pada soal: `4, 1, 13, 7, 0, 2, 8, 11, 3`.

Aturan pohon:

- Root kosong, anak root adalah semua bilangan pada urutan.
- Anak dari sebuah simpul adalah bilangan yang **letaknya setelah** simpul itu dan **nilainya lebih besar**.
- Jalur terpanjang dari root ke daun adalah LMIS.

### File

- `lis_tree.py`: program utama, berisi pembangun pohon, DFS pencari jalur, visualisasi `matplotlib`, dan menu interaktif.

### Persiapan

```
pip install matplotlib
```
`matplotlib` hanya dibutuhkan untuk fitur gambar pohon. Fitur lainnya tetap berjalan tanpa `matplotlib`.

### Langkah Menjalankan (Soal 1)

```
python lis_tree.py          # menjalankan mode menu interaktif
python lis_tree.py --demo   # langsung menampilkan hasil untuk urutan pada soal
```

Menu interaktif:

| Menu | Fungsi |
| ---- | ------ |
| 1 | Jalankan program pada urutan saat ini |
| 2 | Ubah urutan secara manual (pisahkan dengan spasi atau koma) |
| 3 | Muat urutan dari file `.txt` |
| 4 | Buat urutan acak sepanjang `n` |
| 5 | Ganti mode: naik murni (`<`) atau tidak turun (`<=`) |
| 6 | Tampilkan atau sembunyikan pohon di terminal |
| 7 | Tampilkan atau sembunyikan semua jalur (root ke daun) |
| 8 | Gambar pohon dengan `matplotlib` (opsional simpan ke file PNG) |
| 0 | Keluar |

### Output

- Panjang LMIS dan jumlah simpul pohon
- Satu contoh LMIS dan **seluruh** LMIS yang mungkin. Untuk urutan soal: `[4, 7, 8, 11]`, `[1, 7, 8, 11]`, `[1, 2, 8, 11]`, `[0, 2, 8, 11]` (panjang 4)
- Struktur pohon dalam bentuk teks di terminal
- Verifikasi silang dengan algoritma Dynamic Programming (`COCOK` jika panjangnya sama)
- Gambar pohon: jalur LMIS diberi warna merah

### Catatan

Jumlah simpul pohon bisa membesar sangat cepat untuk urutan panjang yang naik terus. Karena itu, program berhenti dengan pesan jika simpul melebihi 200.000 (panjang LMIS tetap ditampilkan dari DP), dan gambar pohon dilewati jika simpul melebihi 300.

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