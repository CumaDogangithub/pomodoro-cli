import io
import os
import tempfile
import unittest
from contextlib import redirect_stdout
from unittest import mock

from pomodoro import cli


class CliTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.env = mock.patch.dict(os.environ, {"POMODORO_HOME": self.tmp.name})
        self.env.start()

    def tearDown(self):
        self.env.stop()
        self.tmp.cleanup()

    def run_cli(self, *argv):
        buf = io.StringIO()
        with redirect_stdout(buf):
            code = cli.main(list(argv))
        return code, buf.getvalue()

    def test_start_records_sessions_and_stats(self):
        with mock.patch.object(cli, "countdown", return_value=True):
            code, out = self.run_cli("start", "-r", "2", "-q", "-t", "proje")
        self.assertEqual(code, 0)
        self.assertIn("tamamlandı", out)

        _, stats = self.run_cli("stats")
        self.assertIn("Bugün      : 2 pomodoro (50 dk)", stats)
        self.assertIn("proje", stats)

    def test_interrupted_start(self):
        with mock.patch.object(cli, "countdown", return_value=False):
            code, out = self.run_cli("start", "-q")
        self.assertEqual(code, 1)
        _, hist = self.run_cli("history")
        self.assertIn("yarım", hist)


if __name__ == "__main__":
    unittest.main()
