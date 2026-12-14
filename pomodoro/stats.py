"""Geçmiş oturumlardan istatistik üretir."""

from collections import Counter
from dataclasses import dataclass
from datetime import date, timedelta
from typing import Dict, Iterable, List, Optional

from pomodoro.storage import Session


@dataclass
class Summary:
    today_pomodoros: int
    today_minutes: int
    week_pomodoros: int
    week_minutes: int
    total_pomodoros: int
    streak_days: int
    by_tag: Dict[str, int]


def _completed_work(sessions: Iterable[Session]) -> List[Session]:
    return [s for s in sessions if s.kind == "work" and s.completed]


def streak(days_with_work: Iterable[date], today: date) -> int:
    """Bugünden (ya da dünden) geriye kesintisiz çalışılan gün sayısı."""
    days = set(days_with_work)
    current = today if today in days else today - timedelta(days=1)
    count = 0
    while current in days:
        count += 1
        current -= timedelta(days=1)
    return count


def summarize(sessions: Iterable[Session], today: Optional[date] = None) -> Summary:
    today = today or date.today()
    week_start = today - timedelta(days=today.weekday())
    work = _completed_work(sessions)

    today_items = [s for s in work if s.start.date() == today]
    week_items = [s for s in work if week_start <= s.start.date() <= today]
    tags = Counter(s.tag or "etiketsiz" for s in work)

    return Summary(
        today_pomodoros=len(today_items),
        today_minutes=sum(s.minutes for s in today_items),
        week_pomodoros=len(week_items),
        week_minutes=sum(s.minutes for s in week_items),
        total_pomodoros=len(work),
        streak_days=streak((s.start.date() for s in work), today),
        by_tag=dict(tags.most_common()),
    )
