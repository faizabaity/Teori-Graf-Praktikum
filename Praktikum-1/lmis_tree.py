"""
Largest Monotonically Increasing Subsequence (LMIS) dengan pendekatan TREE.

Aturan tree (sesuai gambar):
- Root kosong.
- Anak root = semua elemen deret (urutan asli).
- Anak dari sebuah node = elemen-elemen yang LETAKNYA SETELAH node itu
  di deret dan NILAINYA LEBIH BESAR.
- Path terpanjang dari root ke daun = LMIS.
"""

import sys


class TreeTerlaluBesar(Exception):
    """Dilempar kalau jumlah node melebihi batas (mencegah komputer hang)."""


class Node:
    def __init__(self, value, index):
        self.value = value      # nilai bilangan
        self.index = index      # posisi di deret (-1 untuk root)
        self.children = []


def build_tree(seq, strict=True, batas=200000):
    """Bangun tree. strict=True -> naik murni (>), False -> boleh sama (>=)."""
    root = Node(None, -1)
    jumlah = [0]  # penghitung node yang sudah dibuat

    def ok(a, b):  # apakah b boleh jadi anak dari a?
        return b > a if strict else b >= a

    def expand(node):
        for j in range(node.index + 1, len(seq)):
            if node.value is None or ok(node.value, seq[j]):
                jumlah[0] += 1
                if jumlah[0] > batas:
                    raise TreeTerlaluBesar(
                        f"Tree melebihi {batas} node. Gunakan deret yang lebih pendek.")
                child = Node(seq[j], j)
                node.children.append(child)
                expand(child)

    expand(root)
    return root


def all_paths(node, path=None):
    """DFS: kumpulkan semua path root -> daun."""
    path = path or []
    if node.value is not None:
        path = path + [node.value]
    if not node.children:
        return [path]
    result = []
    for c in node.children:
        result.extend(all_paths(c, path))
    return result


def print_tree(node, prefix="", is_last=True):
    """Cetak tree dalam bentuk teks."""
    if node.value is None:
        print("(root)")
    else:
        print(prefix + ("└── " if is_last else "├── ") + str(node.value))
        prefix += "    " if is_last else "│   "
    for i, c in enumerate(node.children):
        print_tree(c, prefix, i == len(node.children) - 1)


def count_nodes(node):
    return 1 + sum(count_nodes(c) for c in node.children)


def lmis_dp(seq, strict=True):
    """Pembanding: LMIS dengan Dynamic Programming O(n^2) untuk verifikasi."""
    n = len(seq)
    if n == 0:
        return 0
    dp = [1] * n
    for i in range(n):
        for j in range(i):
            if (seq[j] < seq[i]) if strict else (seq[j] <= seq[i]):
                dp[i] = max(dp[i], dp[j] + 1)
    return max(dp)


# ---------------------------------------------------------------
# VISUALISASI TREE (matplotlib)
# ---------------------------------------------------------------
MAX_NODES_PLOT = 300  # kalau tree lebih besar dari ini, gambar tidak dibuat


def hitung_posisi(root):
    """Tentukan koordinat (x, y) tiap node.
    - y = kedalaman (root paling atas)
    - x = daun diberi urutan 0,1,2,... ; induk ditaruh di tengah anak-anaknya
    """
    pos = {}
    counter = [0]  # penghitung posisi daun

    def walk(node, depth):
        if not node.children:
            x = counter[0]
            counter[0] += 1
        else:
            xs = [walk(c, depth + 1) for c in node.children]
            x = sum(xs) / len(xs)
        pos[id(node)] = (x, -depth)
        return x

    walk(root, 0)
    return pos


def tandai_lmis(root, max_len):
    """Kembalikan kumpulan id node yang berada di salah satu jalur LMIS."""
    di_lmis = set()

    def walk(node, depth):
        # h = jumlah node pada rantai terpanjang ke bawah (termasuk node ini)
        h = 1 + max((walk(c, depth + 1) for c in node.children), default=0)
        if depth + h - 1 == max_len:  # node ini dilewati jalur terpanjang
            di_lmis.add(id(node))
        return h

    walk(root, 0)
    return di_lmis


def gambar_tree(seq, strict=True, simpan=None, tampilkan=True):
    """Gambar tree. LMIS diberi warna merah.
    simpan   : nama file PNG (opsional), mis. "tree.png"
    tampilkan: True -> buka jendela gambar
    """
    try:
        import matplotlib.pyplot as plt
    except ImportError:
        print("matplotlib belum terpasang. Install dulu: pip install matplotlib")
        return

    try:
        root = build_tree(seq, strict, batas=MAX_NODES_PLOT)
    except TreeTerlaluBesar:
        print(f"Tree lebih dari {MAX_NODES_PLOT} node, gambar dilewati agar tetap terbaca.")
        return

    max_len = max(len(p) for p in all_paths(root))
    pos = hitung_posisi(root)
    di_lmis = tandai_lmis(root, max_len)

    lebar = max(8, len([1 for _ in pos]) * 0.35)
    fig, ax = plt.subplots(figsize=(min(lebar, 24), 7))

    # 1) Gambar garis (edge) dulu supaya ada di belakang lingkaran
    def garis(node):
        for c in node.children:
            x1, y1 = pos[id(node)]
            x2, y2 = pos[id(c)]
            merah = id(node) in di_lmis and id(c) in di_lmis
            ax.plot([x1, x2], [y1, y2],
                    color="crimson" if merah else "gray",
                    linewidth=2.2 if merah else 1, zorder=1)
            garis(c)
    garis(root)

    # 2) Gambar node (lingkaran + angka)
    def titik(node):
        x, y = pos[id(node)]
        merah = id(node) in di_lmis
        ax.scatter(x, y, s=650, zorder=2,
                   facecolor="salmon" if merah else "white",
                   edgecolor="crimson" if merah else "black")
        ax.text(x, y, "" if node.value is None else str(node.value),
                ha="center", va="center", fontsize=9, zorder=3)
        for c in node.children:
            titik(c)
    titik(root)

    ax.set_title(f"Tree LMIS dari {seq}  |  Panjang LMIS = {max_len}  (jalur merah)")
    ax.axis("off")
    fig.tight_layout()

    if simpan:
        fig.savefig(simpan, dpi=150)
        print(f"Gambar disimpan ke {simpan}")
    if tampilkan:
        plt.show()
    plt.close(fig)


def parse_numbers(text):
    text = text.replace(",", " ")
    return [int(x) for x in text.split()]


def solve(seq, strict=True, show_tree=True, show_all=False):
    if not seq:
        print("Deret kosong.")
        return
    try:
        root = build_tree(seq, strict)
    except TreeTerlaluBesar as e:
        print(e)
        print(f"Sebagai pembanding, panjang LMIS (via DP) = {lmis_dp(seq, strict)}")
        return
    paths = all_paths(root)
    max_len = max(len(p) for p in paths)
    best = []
    for p in paths:
        if len(p) == max_len and p not in best:
            best.append(p)

    print(f"\nDeret   : {seq}")
    print(f"Mode    : {'naik murni (<)' if strict else 'tidak turun (<=)'}")
    print(f"Jumlah node tree: {count_nodes(root) - 1}")
    if show_tree:
        print("\n=== STRUKTUR TREE ===")
        print_tree(root)
    if show_all:
        print("\n=== SEMUA PATH (root -> daun) ===")
        for p in paths:
            print(" ->".join(f" {x}" for x in p))
    print(f"\n=== HASIL ===")
    print(f"Panjang LMIS : {max_len}")
    print(f"LMIS pertama : {best[0]}")
    print(f"Semua LMIS   : {len(best)} solusi")
    for b in best:
        print("   ", b)
    print(f"Verifikasi DP: {'COCOK' if lmis_dp(seq, strict) == max_len else 'BEDA'}")


def menu():
    seq = [4, 1, 13, 7, 0, 2, 8, 11, 3]
    strict, show_tree, show_all = True, True, False
    while True:
        print("\n" + "=" * 40)
        print(" LMIS dengan TREE")
        print("=" * 40)
        print(f"Deret saat ini: {seq}")
        print("1. Jalankan")
        print("2. Ubah deret (ketik manual)")
        print("3. Muat deret dari file .txt")
        print("4. Deret acak")
        print(f"5. Mode: {'naik murni' if strict else 'tidak turun'} (ganti)")
        print(f"6. Tampilkan tree: {'ON' if show_tree else 'OFF'} (ganti)")
        print(f"7. Tampilkan semua path: {'ON' if show_all else 'OFF'} (ganti)")
        print("8. Gambar tree (matplotlib)")
        print("0. Keluar")
        c = input("Pilih: ").strip()
        try:
            if c == "1":
                solve(seq, strict, show_tree, show_all)
            elif c == "2":
                seq = parse_numbers(input("Masukkan angka (pisah spasi/koma): "))
            elif c == "3":
                with open(input("Nama file: ").strip()) as f:
                    seq = parse_numbers(f.read())
            elif c == "4":
                import random
                n = int(input("Jumlah elemen: "))
                seq = [random.randint(0, 20) for _ in range(n)]
            elif c == "5":
                strict = not strict
            elif c == "6":
                show_tree = not show_tree
            elif c == "7":
                show_all = not show_all
            elif c == "8":
                nama = input("Simpan ke file PNG? (ketik nama, mis. tree.png, atau Enter untuk lewati): ").strip()
                gambar_tree(seq, strict, simpan=nama or None, tampilkan=True)
            elif c == "0":
                break
            else:
                print("Pilihan tidak valid.")
        except (ValueError, OSError) as e:
            print("Input tidak valid:", e)


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "--demo":
        solve([4, 1, 13, 7, 0, 2, 8, 11, 3], show_tree=False, show_all=False)
    else:
        menu()