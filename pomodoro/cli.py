"""Komut satırı arayüzü."""

import argparse
from datetime import datetime

from pomodoro import __version__
from pomodoro.config import Config
from pomodoro.cycle import plan
from pomodoro.notify import notify
from pomodoro.stats import summarize
from pomodoro.storage import History, Session
from pomodoro.timer import countdown

LABELS = {
    "work": "Odak     ",
    "short_break": "Kısa mola",
    "long_break": "Uzun mola",
}


def cmd_start(args) -> int:
    config = Config(
        work_minutes=args.work,
        short_break_minutes=args.short_break,
        long_break_minutes=args.long_break,
        rounds_before_long_break=args.every,
    )
    history = History()
    for kind, minutes in plan(config, args.rounds):
        started = datetime.now().isoformat(timespec="seconds")
        finished = countdown(minutes * 60, label=LABELS[kind])
        history.add(
            Session(
                kind=kind,
                started_at=started,
                minutes=minutes,
                completed=finished,
                tag=args.tag if kind == "work" else None,
            )
        )
        if not finished:
            print("Durduruldu.")
            return 1
        if not args.quiet:
            notify("Pomodoro", f"{LABELS[kind].strip()} bitti")
    print("Tüm turlar tamamlandı.")
    return 0


def cmd_stats(args) -> int:
    summary = summarize(History().load())
    print(f"Bugün      : {summary.today_pomodoros} pomodoro ({summary.today_minutes} dk)")
    print(f"Bu hafta   : {summary.week_pomodoros} pomodoro ({summary.week_minutes} dk)")
    print(f"Toplam     : {summary.total_pomodoros} pomodoro")
    print(f"Seri       : {summary.streak_days} gün")
    if summary.by_tag:
        print("Etiketler  :")
        for tag, count in summary.by_tag.items():
            print(f"  {tag:<15} {count}")
    return 0


def cmd_history(args) -> int:
    sessions = [s for s in History().load() if s.kind == "work"]
    if not sessions:
        print("Henüz kayıtlı oturum yok.")
        return 0
    for s in sessions[-args.limit:]:
        status = "tamam" if s.completed else "yarım"
        tag = f" [{s.tag}]" if s.tag else ""
        print(f"{s.start:%d.%m.%Y %H:%M}  {s.minutes:>3} dk  {status}{tag}")
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="pomodoro",
        description="Terminalde çalışan Pomodoro zamanlayıcısı",
    )
    parser.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    sub = parser.add_subparsers(dest="command")

    start = sub.add_parser("start", help="Pomodoro turlarını başlat")
    start.add_argument("-r", "--rounds", type=int, default=4, help="Çalışma turu sayısı")
    start.add_argument("-w", "--work", type=int, default=25, help="Çalışma süresi (dk)")
    start.add_argument("-s", "--short-break", type=int, default=5, help="Kısa mola (dk)")
    start.add_argument("-l", "--long-break", type=int, default=15, help="Uzun mola (dk)")
    start.add_argument("-e", "--every", type=int, default=4, help="Kaç turda bir uzun mola")
    start.add_argument("-t", "--tag", help="Oturum etiketi (ör. ders, proje)")
    start.add_argument("-q", "--quiet", action="store_true", help="Bildirim gönderme")
    start.set_defaults(func=cmd_start)

    stats = sub.add_parser("stats", help="İstatistikleri göster")
    stats.set_defaults(func=cmd_stats)

    hist = sub.add_parser("history", help="Son çalışma oturumlarını listele")
    hist.add_argument("-n", "--limit", type=int, default=10, help="Gösterilecek kayıt sayısı")
    hist.set_defaults(func=cmd_history)
    return parser


def main(argv=None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    if not getattr(args, "func", None):
        parser.print_help()
        return 0
    return args.func(args)
