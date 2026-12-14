"""Tur bittiğinde kullanıcıyı uyarır."""

import shutil
import subprocess
import sys


def bell(out=None) -> None:
    out = out or sys.stdout
    out.write("\a")
    out.flush()


def notify(title: str, message: str) -> None:
    """Terminal zili çalar; varsa masaüstü bildirimi de gönderir."""
    bell()
    try:
        if sys.platform == "darwin" and shutil.which("osascript"):
            script = f'display notification "{message}" with title "{title}"'
            subprocess.run(["osascript", "-e", script], check=False)
        elif shutil.which("notify-send"):
            subprocess.run(["notify-send", title, message], check=False)
    except OSError:
        pass
