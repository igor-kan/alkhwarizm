"""Check a multi-node resource budget against a free-tier capacity limit."""
from itertools import combinations

NODE_MEM_GB = 24.0  # total Oracle Ampere A1 free RAM example

WORKLOADS = {
    "agent-gateway": 4.0,
    "chromium": 2.0,
    "vector-db": 4.0,
    "ollama-7b": 8.0,
    "watchdog": 0.5,
}


def fits(selected):
    return sum(WORKLOADS[w] for w in selected) <= NODE_MEM_GB


if __name__ == "__main__":
    names = list(WORKLOADS)
    best = []
    for r in range(1, len(names) + 1):
        for combo in combinations(names, r):
            if fits(combo) and len(combo) > len(best):
                best = list(combo)
    used = sum(WORKLOADS[w] for w in best)
    print("selected:", best)
    print(f"memory: {used:.1f} GB / {NODE_MEM_GB:.1f} GB")
