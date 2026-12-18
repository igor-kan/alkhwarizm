"""Toy 'Intelligence-per-Dollar' router: pick the cheapest model that clears a task tier."""

MODELS = {
    # name: (input $/1M, output $/1M, reasoning tier, latency ms)
    "gemini-1.5-pro": (1.25, 5.00, 3, 900),
    "claude-3.5-sonnet": (3.00, 15.00, 4, 700),
    "claude-4.5-opus": (15.00, 75.00, 5, 1500),
    "groq-llama": (0.05, 0.10, 2, 120),
    "local-ollama": (0.0, 0.0, 2, 400),
}


def cost(model, in_tokens, out_tokens):
    cin, cout, _, _ = MODELS[model]
    return (cin * in_tokens + cout * out_tokens) / 1_000_000


def route(required_tier, in_tokens, out_tokens, max_latency_ms=1000, budget=0.0):
    candidates = []
    for name, (_, _, tier, latency) in MODELS.items():
        if tier < required_tier or latency > max_latency_ms:
            continue
        c = cost(name, in_tokens, out_tokens)
        if budget and c > budget:
            continue
        candidates.append((c, latency, name))
    return min(candidates) if candidates else None


if __name__ == "__main__":
    for tier, ins, outs, lat, bud in [
        (3, 300_000, 2_000, 2000, None),   # long-context research
        (5, 4_000, 2_000, 2000, None),     # high-stakes audit
        (2, 500, 500, 200, 0.01),          # chat latency-sensitive
    ]:
        best = route(tier, ins, outs, lat or 10000, bud or 0)
        print(f"tier={tier} in={ins} out={outs} -> {best[2]} cost=${best[0]:.4f}")
