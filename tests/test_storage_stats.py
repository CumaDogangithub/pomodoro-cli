import tempfile
import unittest
from datetime import date
from pathlib import Path

from pomodoro.stats import streak, summarize
from pomodoro.storage import History, Session


class HistoryTest(unittest.TestCase):
    def test_roundtrip(self):
        with tempfile.TemporaryDirectory() as d:
            h = History(Path(d) / "history.json")
            self.assertEqual(h.load(), [])
            h.add(Session(kind="work", started_at="2026-12-14T10:00:00", minutes=25, tag="ders"))
            loaded = h.load()
            self.assertEqual(len(loaded), 1)
            self.assertEqual(loaded[0].tag, "ders")

    def test_corrupt_file_is_empty(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "history.json"
            p.write_text("{bozuk", encoding="utf-8")
            self.assertEqual(History(p).load(), [])


class StatsTest(unittest.TestCase):
    def test_streak(self):
        today = date(2026, 12, 14)
        days = [date(2026, 12, 14), date(2026, 12, 13), date(2026, 12, 11)]
        self.assertEqual(streak(days, today), 2)

    def test_streak_counts_from_yesterday(self):
        today = date(2026, 12, 14)
        self.assertEqual(streak([date(2026, 12, 13)], today), 1)

    def test_summary(self):
        sessions = [
            Session("work", "2026-12-14T09:00:00", 25, tag="ders"),
            Session("short_break", "2026-12-14T09:25:00", 5),
            Session("work", "2026-12-14T09:30:00", 25, completed=False),
            Session("work", "2026-12-13T20:00:00", 25),
        ]
        s = summarize(sessions, today=date(2026, 12, 14))
        self.assertEqual(s.today_pomodoros, 1)
        self.assertEqual(s.today_minutes, 25)
        self.assertEqual(s.total_pomodoros, 2)
        self.assertEqual(s.streak_days, 2)
        self.assertEqual(s.by_tag, {"ders": 1, "etiketsiz": 1})


if __name__ == "__main__":
    unittest.main()
