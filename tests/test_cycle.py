import unittest

from pomodoro.config import Config
from pomodoro.cycle import plan


class PlanTest(unittest.TestCase):
    def test_long_break_every_fourth_round(self):
        kinds = [k for k, _ in plan(Config(), 5)]
        self.assertEqual(
            kinds,
            ["work", "short_break", "work", "short_break", "work", "short_break",
             "work", "long_break", "work"],
        )

    def test_single_round_has_no_break(self):
        self.assertEqual(list(plan(Config(work_minutes=10), 1)), [("work", 10)])

    def test_invalid_config(self):
        with self.assertRaises(ValueError):
            Config(work_minutes=0)


if __name__ == "__main__":
    unittest.main()
