"""Geri sayım ve süre biçimlendirme."""

import sys
import time
from typing import Callable, Optional


def format_seconds(seconds: int) -> str:
    """Saniyeyi MM:SS biçimine çevirir (60 dakikayı aşarsa HH:MM:SS)."""
    if seconds < 0:
        seconds = 0
    hours, rest = divmod(int(seconds), 3600)
    minutes, secs = divmod(rest, 60)
    if hours:
        return f"{hours:02d}:{minutes:02d}:{secs:02d}"
    return f"{minutes:02d}:{secs:02d}"


def progress_bar(elapsed: int, total: int, width: int = 30) -> str:
    """Basit bir ilerleme çubuğu döndürür."""
    if total <= 0:
        return "[" + "#" * width + "]"
    ratio = min(max(elapsed / total, 0.0), 1.0)
    filled = int(round(ratio * width))
    return "[" + "#" * filled + "-" * (width - filled) + "]"


def countdown(
    total_seconds: int,
    label: str = "",
    tick: float = 1.0,
    sleep: Callable[[float], None] = time.sleep,
    out=None,
) -> bool:
    """Geri sayımı çalıştırır. Tamamlanırsa True, Ctrl+C ile kesilirse False döner."""
    out = out or sys.stdout
    elapsed = 0
    try:
        while elapsed < total_seconds:
            remaining = total_seconds - elapsed
            line = f"\r{label} {format_seconds(remaining)} {progress_bar(elapsed, total_seconds)}"
            out.write(line)
            out.flush()
            sleep(tick)
            elapsed += int(tick) or 1
    except KeyboardInterrupt:
        out.write("\n")
        return False
    out.write(f"\r{label} {format_seconds(0)} {progress_bar(1, 1)}\n")
    out.flush()
    return True
