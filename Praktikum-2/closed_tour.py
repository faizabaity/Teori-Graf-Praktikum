import argparse
import random
import sys

from visualization import (N, MOVES, valid_moves, parse_start, to_notation,
                           print_board, draw_tour)

def is_knight_move(a, b):
    dr, dc = b[0] - a[0], b[1] - a[1]
    return (dr, dc) in MOVES

def solve_closed_tour(start):
    visited = [[False] * N for _ in range(N)]
    path = [start]
    visited[start[0]][start[1]] = True

    def backtrack(r, c):
        if len(path) == N * N:
            return is_knight_move((r, c), start)

        if not valid_moves(start[0], start[1], visited):
            return False

        candidates = valid_moves(r, c, visited)
        candidates.sort(key=lambda p: len(valid_moves(p[0], p[1], visited)))

        for nr, nc in candidates:
            visited[nr][nc] = True
            path.append((nr, nc))
            if backtrack(nr, nc):
                return True
            path.pop()
            visited[nr][nc] = False
        return False

    sys.setrecursionlimit(10000)
    return path if backtrack(*start) else None

def main():
    parser = argparse.ArgumentParser(description="Knight's Tour 8x8 - Closed Tour")
    parser.add_argument("--start", default="a8",
                        help="posisi awal: notasi catur (e4) atau 'baris,kolom' (0-7)")
    parser.add_argument("--random", action="store_true", help="posisi awal acak")
    parser.add_argument("--save", help="simpan gambar ke file (misal hasil.png)")
    args = parser.parse_args()

    if args.random:
        start = (random.randrange(N), random.randrange(N))
    else:
        try:
            start = parse_start(args.start)
        except (ValueError, IndexError):
            parser.error(f"posisi awal '{args.start}' tidak valid. "
                         "Gunakan notasi catur (a1-h8) atau 'baris,kolom' (0-7).")

    print(f"Posisi awal: {to_notation(*start)}")
    path = solve_closed_tour(start)
    if path is None:
        print("Tidak ditemukan solusi.")
        return

    print(f"Solusi ditemukan, {len(path)} langkah. "
          f"Berakhir di {to_notation(*path[-1])}, "
          f"kembali ke {to_notation(*path[0])} dengan 1 langkah kuda.")
    print("Urutan:", " -> ".join(to_notation(r, c) for r, c in path),
          "->", to_notation(*path[0]))
    print()
    print_board(path)

    draw_tour(path, title="Knight's Tour (Closed Tour)", closed=True,
              save_path=args.save, show=not args.save)

if __name__ == "__main__":
    main()
