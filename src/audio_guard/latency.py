from __future__ import annotations

from dataclasses import dataclass, field
from math import isfinite

from .models import Verdict


def _finite_number(value: object) -> bool:
    # Reject booleans and numeric strings at the same boundary as missing data.
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        return False
    try:
        return isfinite(value)
    except OverflowError:
        return False  # An integer too large for the timing representation.


@dataclass(frozen=True, slots=True)
class Stage:
    name: str
    budget_ms: int
    started_at_ms: float
    completed_at_ms: float | None = None

    @property
    def elapsed_ms(self) -> float | None:
        if self.completed_at_ms is None:
            return None
        if not _finite_number(self.started_at_ms) or not _finite_number(self.completed_at_ms):
            return None
        elapsed = self.completed_at_ms - self.started_at_ms
        if not _finite_number(elapsed) or elapsed < 0:
            return None
        return elapsed

    @property
    def verdict(self) -> Verdict:
        elapsed = self.elapsed_ms
        if elapsed is None or not _finite_number(self.budget_ms) or self.budget_ms < 0:
            return Verdict.INCOMPLETE
        if elapsed > self.budget_ms:
            return Verdict.EXCEEDED_BUDGET
        return Verdict.WITHIN_BUDGET


@dataclass
class LatencyGate:
    stages: list[Stage] = field(default_factory=list)

    def record(
        self,
        name: str,
        budget_ms: int,
        started_at_ms: float,
        completed_at_ms: float | None = None,
    ) -> None:
        self.stages.append(
            Stage(
                name=name,
                budget_ms=budget_ms,
                started_at_ms=started_at_ms,
                completed_at_ms=completed_at_ms,
            )
        )

    @property
    def verdict(self) -> Verdict:
        verdicts = [stage.verdict for stage in self.stages]
        if not verdicts or Verdict.INCOMPLETE in verdicts:
            return Verdict.INCOMPLETE
        if Verdict.EXCEEDED_BUDGET in verdicts:
            return Verdict.EXCEEDED_BUDGET
        return Verdict.WITHIN_BUDGET

    @property
    def displayable(self) -> bool:
        return self.verdict is Verdict.WITHIN_BUDGET

    def report(self) -> list[tuple[str, float | None, int, bool]]:
        return [
            (stage.name, stage.elapsed_ms, stage.budget_ms, stage.verdict is Verdict.WITHIN_BUDGET)
            for stage in self.stages
        ]
