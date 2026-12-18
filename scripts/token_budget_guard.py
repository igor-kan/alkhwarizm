"""Hard stop for agent token spend: raises once the daily budget is exceeded."""


class TokenBudgetGuard:
    def __init__(self, daily_usd: float, price_in: float, price_out: float):
        self.daily_usd = daily_usd
        self.price_in = price_in
        self.price_out = price_out
        self.spent = 0.0
        self.calls = []

    def check(self, in_tokens: int, out_tokens: int) -> float:
        estimate = (self.price_in * in_tokens + self.price_out * out_tokens) / 1_000_000
        if self.spent + estimate > self.daily_usd:
            raise RuntimeError(
                f"Budget exceeded: spent=${self.spent:.2f}, next=${estimate:.2f}, cap=${self.daily_usd:.2f}"
            )
        return estimate

    def charge(self, in_tokens: int, out_tokens: int) -> float:
        est = self.check(in_tokens, out_tokens)
        self.spent += est
        self.calls.append((in_tokens, out_tokens, est))
        return est


if __name__ == "__main__":
    guard = TokenBudgetGuard(daily_usd=2.0, price_in=15.0, price_out=75.0)
    for i in range(1, 20):
        try:
            guard.charge(2000, 1000)
        except RuntimeError as e:
            print(f"stopped after {i-1} calls: {e}")
            break
    print(f"spent=${guard.spent:.2f} calls={len(guard.calls)}")
