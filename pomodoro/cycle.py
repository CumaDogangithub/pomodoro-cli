"""Çalışma ve mola sırasını belirler."""

from typing import Iterator, Tuple

from pomodoro.config import Config


def plan(config: Config, rounds: int) -> Iterator[Tuple[str, int]]:
    """(tür, dakika) çiftlerini sırayla verir.

    Her çalışma turunun ardından kısa mola gelir, her
    `rounds_before_long_break` turda bir uzun mola verilir.
    Son çalışma turundan sonra mola eklenmez.
    """
    for i in range(1, rounds + 1):
        yield "work", config.work_minutes
        if i == rounds:
            break
        if i % config.rounds_before_long_break == 0:
            yield "long_break", config.long_break_minutes
        else:
            yield "short_break", config.short_break_minutes
