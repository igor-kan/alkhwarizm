"""Reset-window simulation for the 'Limit Logic' engine.

Models fixed-point and sliding-window resets, refill scheduling, and the
weighted priority-routing score described in the article.
"""
from dataclasses import dataclass, field
from datetime import datetime, timedelta


@dataclass
class UsageState:
    service: str
    alias: str
    limit: int
    reset_type: str          # 'fixed' or 'sliding'
    window: timedelta = timedelta(hours=5)
    used: int = 0
    first_use: datetime | None = None
    last_reset: datetime | None = None
    refill_due: datetime | None = None

    def reset_at(self, now: datetime) -> datetime:
        if self.reset_type == "sliding" and self.first_use:
            return self.first_use + self.window
        if self.reset_type == "fixed" and self.last_reset:
            return self.last_reset + timedelta(days=1)
        return now

    def remaining(self, now: datetime) -> int:
        r = self.reset_at(now)
        if now >= r:
            self.used = 0
            self.first_use = None
            if self.reset_type == "fixed":
                self.last_reset = now
        return max(0, self.limit - self.used)

    def consume(self, now: datetime, n: int = 1):
        if self.remaining(now) < n:
            raise RuntimeError(f"{self.service}/{self.alias} has no quota")
        if self.first_use is None:
            self.first_use = now
        if self.last_reset is None:
            self.last_reset = now
        self.used += n
        if self.reset_type == "sliding":
            self.refill_due = self.first_use + self.window


def priority(state: UsageState, now: datetime, wf=0.7, wr=0.3, tau=3600.0) -> float:
    frac = state.remaining(now) / state.limit
    wait = max(0.0, (state.reset_at(now) - now).total_seconds())
    return wf * frac + wr * (1.0 / (1.0 + wait / tau))


def next_best(states, now):
    live = [s for s in states if s.remaining(now) > 0]
    return max(live, key=lambda s: priority(s, now)) if live else None


if __name__ == "__main__":
    now = datetime(2026, 1, 26, 9, 0)
    states = [
        UsageState("Claude", "Personal", 15, "sliding", used=15, first_use=now - timedelta(hours=2)),
        UsageState("Gemini", "Work", 50, "fixed", used=10, last_reset=now - timedelta(hours=20)),
        UsageState("Perplexity", "Personal", 5, "fixed", used=4, last_reset=now - timedelta(hours=23)),
    ]
    for s in states:
        print(f"{s.service:11s} remaining={s.remaining(now):3d}/{s.limit:<3d} "
              f"reset={s.reset_at(now):%H:%M} score={priority(s, now):.3f}")
    nxt = next_best(states, now)
    print("next best ->", f"{nxt.service}/{nxt.alias}" if nxt else "none")
