"""Varsayılan süreler ve ayarlar."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Config:
    work_minutes: int = 25
    short_break_minutes: int = 5
    long_break_minutes: int = 15
    rounds_before_long_break: int = 4

    def __post_init__(self):
        for name in ("work_minutes", "short_break_minutes", "long_break_minutes"):
            if getattr(self, name) <= 0:
                raise ValueError(f"{name} pozitif olmalı")
        if self.rounds_before_long_break < 1:
            raise ValueError("rounds_before_long_break en az 1 olmalı")
