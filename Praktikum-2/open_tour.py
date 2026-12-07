import argparse
import random
import sys

from visualization import (N, valid_moves, parse_start, to_notation,
                    print_board, draw_tour)

def solve_open_tour(start):
    visited = [[False] * N for _ in range(N)]
    path = [start]
    visited[start[0]][start[1]] = True

    def backtrack(r, c):
        if len(path) == N * N:
            return True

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
    parser = argparse.ArgumentParser(description="Knight's Tour 8x8 - Open Tour")
    parser.add_argument("--start", default="a8",
                        help="posisi awal: notasi catur (e4) atau 'baris,kolom' (0-7)")
    parser.add_argument("--random", action="store_true", help="posisi awal acak")
    parser.add_argument("--save", help="simpan gambar ke file (misal hasil.png)")
    args = parser.parse_args()

    start = (random.randrange(N), random.randrange(N)) if args.random \
        else parse_start(args.start)

    print(f"Posisi awal: {to_notation(*start)}")
    path = solve_open_tour(start)
    if path is None:
        print("Tidak ditemukan solusi.")
        return

    print(f"Solusi ditemukan, {len(path)} langkah. "
          f"Berakhir di {to_notation(*path[-1])}")
    print("Urutan:", " -> ".join(to_notation(r, c) for r, c in path))
    print()
    print_board(path)

    draw_tour(path, title="Knight's Tour (Open Tour)",
              save_path=args.save, show=not args.save)

if __name__ == "__main__":
    main()