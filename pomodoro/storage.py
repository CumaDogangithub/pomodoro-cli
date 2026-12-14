"""Tamamlanan oturumları JSON dosyasında saklar."""

import json
import os
from dataclasses import asdict, dataclass
from datetime import datetime
from pathlib import Path
from typing import List, Optional


def default_path() -> Path:
    env = os.environ.get("POMODORO_HOME")
    base = Path(env) if env else Path.home() / ".pomodoro"
    return base / "history.json"


@dataclass
class Session:
    kind: str  # "work", "short_break", "long_break"
    started_at: str  # ISO 8601
    minutes: int
    completed: bool = True
    tag: Optional[str] = None

    @property
    def start(self) -> datetime:
        return datetime.fromisoformat(self.started_at)


class History:
    def __init__(self, path: Optional[Path] = None):
        self.path = Path(path) if path else default_path()

    def load(self) -> List[Session]:
        if not self.path.exists():
            return []
        try:
            raw = json.loads(self.path.read_text(encoding="utf-8"))
        except json.JSONDecodeError:
            return []
        return [Session(**item) for item in raw]

    def save(self, sessions: List[Session]) -> None:
        self.path.parent.mkdir(parents=True, exist_ok=True)
        tmp = self.path.with_suffix(".tmp")
        tmp.write_text(
            json.dumps([asdict(s) for s in sessions], ensure_ascii=False, indent=2),
            encoding="utf-8",
        )
        tmp.replace(self.path)

    def add(self, session: Session) -> None:
        sessions = self.load()
        sessions.append(session)
        self.save(sessions)
