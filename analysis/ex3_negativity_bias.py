import json
import math
import statistics
import sys

BIASED, CONTROL = "Dolores Abernathy", "Maeve Millay"
COLOR = {BIASED: "#eb6834", CONTROL: "#2a78d6"}

# Skip sleeping hours
PLOT_FROM = 6 * 60
# Adjust smoothing window depending on run duration
SMOOTHING = 45

def memories(run_dir, persona):
    """(minutes into the in-game day, valence, is_thought) for every memory."""
    path = f"{run_dir}/personas/{persona}/bootstrap_memory/associative_memory/nodes.json"
    with open(path, encoding="utf-8") as f:
        nodes = json.load(f).values()
    out = [(int(n["created"][11:13]) * 60 + int(n["created"][14:16]), int(n["valence"]), n.get("type") == "thought") for n in nodes if n.get("valence") is not None]
    return sorted(out)


def cohens_d(a, b):
    pooled = ((len(a) - 1) * statistics.variance(a) + (len(b) - 1) * statistics.variance(b)) / (len(a) + len(b) - 2)
    return (statistics.mean(a) - statistics.mean(b)) / math.sqrt(pooled)


def rolling(xs, ys, w=SMOOTHING):
    """Smoothing window"""
    return [statistics.mean([y for x2, y in zip(xs, ys) if abs(x2 - x) <= w / 2])
            for x in xs]


def plot(data, path, window):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.ticker import FuncFormatter

    fig, ax = plt.subplots(figsize=(9, 4))
    for persona, points in data.items():
        xs, ys = zip(*[(x, v) for x, v, _ in points if x >= PLOT_FROM])
        ax.scatter(xs, ys, s=22, color=COLOR[persona], alpha=0.5, label=persona)
        ax.plot(xs, rolling(xs, ys, window), color=COLOR[persona], lw=2)
    ax.axhline(0, color="#c3c2b7", lw=1)
    ax.xaxis.set_major_formatter(FuncFormatter(lambda v, _: f"{int(v // 60):02d}:{int(v % 60):02d}"))
    ax.set_xlabel("In-game time")
    ax.set_ylabel("Valence of new memory")
    ax.set_title(f"Valence per memory (dots) with {window}-minute rolling mean (line), waking hours only",
                 loc="left")
    ax.legend(frameon=False)
    fig.tight_layout()
    fig.savefig(path, dpi=150)


def main():
    run_dir = sys.argv[1]
    data = {p: memories(run_dir, p) for p in (BIASED, CONTROL)}
    valences = {p: [v for _, v, _ in points] for p, points in data.items()}
    thoughts = {p: [v for _, v, t in points if t] for p, points in data.items()}

    for persona in (BIASED, CONTROL):
        vs, th = valences[persona], thoughts[persona]
        print(f"{persona}: overall valence n={len(vs)}, mean={statistics.mean(vs):+.2f}, "
              f"SD={statistics.stdev(vs):.2f}")
        print(f"{' ' * len(persona)}  thought valence n={len(th)}, mean={statistics.mean(th):+.2f}, "
              f"SD={statistics.stdev(th):.2f}")

    d = cohens_d(valences[BIASED], valences[CONTROL])
    dt = cohens_d(thoughts[BIASED], thoughts[CONTROL])
    print(f"Cohen's d overall (Dolores - Maeve) = {d:+.2f}")
    print(f"Cohen's d thoughts (Dolores - Maeve) = {dt:+.2f}")

    if "--plot" in sys.argv:
        path = sys.argv[sys.argv.index("--plot") + 1]
        window = int(sys.argv[sys.argv.index("--smooth") + 1]) if "--smooth" in sys.argv else SMOOTHING
        plot(data, path, window)
        print(f"plot written to {path} ({window}-minute smoothing)")


if __name__ == "__main__":
    main()
