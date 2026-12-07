N = 8
MOVES = [(2, 1), (1, 2), (-1, 2), (-2, 1),
         (-2, -1), (-1, -2), (1, -2), (2, -1)]

def valid_moves(r, c, visited):
    result = []
    for dr, dc in MOVES:
        nr, nc = r + dr, c + dc
        if 0 <= nr < N and 0 <= nc < N and not visited[nr][nc]:
            result.append((nr, nc))
    return result

def parse_start(text):
    text = text.strip().lower()
    if "," in text:
        r, c = text.split(",")
        r, c = int(r), int(c)
    else:
        c = ord(text[0]) - ord("a")
        r = N - int(text[1:])
    if not (0 <= r < N and 0 <= c < N):
        raise ValueError("Posisi awal di luar papan 8x8")
    return r, c

def to_notation(r, c):
    return f"{chr(ord('a') + c)}{N - r}"

def print_board(path):
    board = [[0] * N for _ in range(N)]
    for i, (r, c) in enumerate(path, start=1):
        board[r][c] = i
    for row in board:
        print(" ".join(f"{v:2d}" for v in row))

def draw_tour(path, title="Knight's Tour", closed=False,
              save_path=None, show=True):

    import matplotlib
    if save_path and not show:
        matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    fig, ax = plt.subplots(figsize=(8, 8))

    for r in range(N):
        for c in range(N):
            color = "#f0d9b5" if (r + c) % 2 == 0 else "#b58863"
            ax.add_patch(plt.Rectangle((c, N - 1 - r), 1, 1, color=color))

    xs = [c + 0.5 for r, c in path]
    ys = [N - 1 - r + 0.5 for r, c in path]
    ax.plot(xs, ys, "-", color="#2a6fdb", linewidth=2, alpha=0.85, zorder=2)

    if closed:
        ax.plot([xs[-1], xs[0]], [ys[-1], ys[0]], "--", color="#e74c3c",
                linewidth=2, alpha=0.9, zorder=2)

    for i, (r, c) in enumerate(path, start=1):
        ax.text(c + 0.5, N - 1 - r + 0.5, str(i), ha="center", va="center",
                fontsize=8, zorder=4,
                bbox=dict(boxstyle="circle,pad=0.2", fc="white", ec="none",
                          alpha=0.8))

    ax.scatter(xs[0], ys[0], s=500, c="#2ecc71", edgecolors="black", zorder=3)
    ax.scatter(xs[-1], ys[-1], s=500, c="#e74c3c", edgecolors="black", zorder=3)
    ax.text(xs[0], ys[0], "1", ha="center", va="center", fontsize=9,
            fontweight="bold", zorder=5)
    ax.text(xs[-1], ys[-1], str(len(path)), ha="center", va="center",
            fontsize=9, fontweight="bold", zorder=5)

    ax.set_xticks([i + 0.5 for i in range(N)])
    ax.set_xticklabels([chr(ord("a") + i) for i in range(N)])
    ax.set_yticks([i + 0.5 for i in range(N)])
    ax.set_yticklabels([str(i + 1) for i in range(N)])
    ax.set_xlim(0, N)
    ax.set_ylim(0, N)
    ax.set_aspect("equal")
    ax.set_title(f"{title}  |  Awal: {to_notation(*path[0])}  "
                 f"Akhir: {to_notation(*path[-1])}")

    plt.tight_layout()
    if save_path:
        plt.savefig(save_path, dpi=150)
        print(f"Gambar disimpan ke {save_path}")
    if show:
        plt.show()
    plt.close(fig)