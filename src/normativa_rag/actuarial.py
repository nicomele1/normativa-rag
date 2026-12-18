"""Transparent educational whole-life annuity calculator."""

from dataclasses import dataclass


@dataclass(frozen=True)
class ReserveResult:
    reserve: float
    months: int
    formula: str


def compute_annuity_reserve(age: int, sex: str, monthly_pension: float, technical_rate: float, indexation: float) -> ReserveResult:
    """Compute a simplified monthly annuity-due reserve.

    Formula: sum_{t=0}^{n-1} pension*(1+indexation)^floor(t/12) / (1+technical_rate/12)^t,
    using an illustrative RV08-style remaining-life fixture, not a certified quote.
    """
    if not 0 <= age <= 120 or monthly_pension < 0 or technical_rate <= -1 or indexation <= -1:
        raise ValueError("invalid actuarial input")
    if sex.lower() not in {"m", "f", "male", "female"}:
        raise ValueError("sex must be M/F")
    remaining_years = max(1, 85 - age)
    months = remaining_years * 12
    monthly_rate = (1 + technical_rate) ** (1 / 12) - 1
    reserve = sum(monthly_pension * (1 + indexation) ** (month // 12) / (1 + monthly_rate) ** month for month in range(months))
    return ReserveResult(round(reserve, 2), months, "sum pension*(1+indexation)^floor(t/12)/(1+i_m)^t, t=0..n-1")
