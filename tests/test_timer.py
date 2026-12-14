import io
import unittest

from pomodoro.timer import countdown, format_seconds, progress_bar


class FormatSecondsTest(unittest.TestCase):
    def test_minutes_and_seconds(self):
        self.assertEqual(format_seconds(25 * 60), "25:00")
        self.assertEqual(format_seconds(61), "01:01")

    def test_hours(self):
        self.assertEqual(format_seconds(3600 + 5), "01:00:05")

    def test_negative_is_zero(self):
        self.assertEqual(format_seconds(-3), "00:00")


class ProgressBarTest(unittest.TestCase):
    def test_half(self):
        self.assertEqual(progress_bar(5, 10, width=10), "[#####-----]")

    def test_clamped(self):
        self.assertEqual(progress_bar(20, 10, width=4), "[####]")


class CountdownTest(unittest.TestCase):
    def test_completes_without_real_sleep(self):
        calls = []
        out = io.StringIO()
        done = countdown(3, label="Test", sleep=calls.append, out=out)
        self.assertTrue(done)
        self.assertEqual(len(calls), 3)
        self.assertIn("00:00", out.getvalue())

    def test_interrupt_returns_false(self):
        def boom(_):
            raise KeyboardInterrupt

        self.assertFalse(countdown(5, sleep=boom, out=io.StringIO()))


if __name__ == "__main__":
    unittest.main()
