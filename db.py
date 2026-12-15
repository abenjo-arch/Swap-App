"""Saving and loading data.

For now this saves to CSV files in a `data/` folder on your computer, so you
can build and test without any setup. Before you deploy (build step 4), we'll
swap the inside of these functions for Google Sheets. The rest of the app
won't need to change, because it only calls these functions.
"""

import csv
import random
from datetime import date, datetime, timedelta
from pathlib import Path

DATA_DIR = Path(__file__).parent / "data"
USERS_FILE = DATA_DIR / "users.csv"
EVENTS_FILE = DATA_DIR / "events.csv"
CHECKINS_FILE = DATA_DIR / "checkins.csv"

USER_COLUMNS = ["user_code", "created_at", "time_stealer", "want_more", "current_swap"]
EVENT_COLUMNS = ["user_code", "event", "timestamp"]
CHECKIN_COLUMNS = [
    "user_code", "date", "swapped", "sleep_hours", "mood",
    "normal_day", "screen_time", "substances", "logged_at",
]

# Word lists for friendly user codes like "blue-river-42".
ADJECTIVES = ["blue", "calm", "bright", "quiet", "bold", "golden", "swift", "soft", "wild", "lucky"]
NOUNS = ["river", "fox", "moon", "pine", "wave", "cloud", "stone", "comet", "maple", "tiger"]


def _now():
    return datetime.now().isoformat(timespec="seconds")


def _read_rows(path):
    """Read every row of a CSV file as a list of dicts."""
    if not path.exists():
        return []
    with open(path, newline="") as f:
        return list(csv.DictReader(f))


def _append_row(path, columns, row):
    """Add one row to a CSV file, creating the file (with headers) if needed."""
    DATA_DIR.mkdir(exist_ok=True)
    is_new = not path.exists()
    with open(path, "a", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=columns)
        if is_new:
            writer.writeheader()
        writer.writerow(row)


def new_user_code():
    """Make a random code like 'blue-river-42' that no one else has."""
    taken = {row["user_code"] for row in _read_rows(USERS_FILE)}
    while True:
        code = f"{random.choice(ADJECTIVES)}-{random.choice(NOUNS)}-{random.randint(10, 99)}"
        if code not in taken:
            return code


def create_user(user_code, time_stealer, want_more, current_swap):
    _append_row(USERS_FILE, USER_COLUMNS, {
        "user_code": user_code,
        "created_at": _now(),
        "time_stealer": time_stealer,
        "want_more": want_more,
        "current_swap": current_swap,
    })


def get_user(user_code):
    """Return the user's row as a dict, or None if the code doesn't exist."""
    for row in _read_rows(USERS_FILE):
        if row["user_code"] == user_code:
            return row
    return None


def log_event(user_code, event):
    """Record that something happened, e.g. 'onboarding_finished'.

    These rows are what you'll use later to work out completion and retention.
    """
    _append_row(EVENTS_FILE, EVENT_COLUMNS, {
        "user_code": user_code,
        "event": event,
        "timestamp": _now(),
    })


# ---- Daily check-ins ----

def _write_rows(path, columns, rows):
    """Replace a CSV file's contents with these rows."""
    DATA_DIR.mkdir(exist_ok=True)
    with open(path, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=columns)
        writer.writeheader()
        writer.writerows(rows)


def get_checkins(user_code):
    """All of this user's check-ins, oldest first."""
    rows = [r for r in _read_rows(CHECKINS_FILE) if r["user_code"] == user_code]
    return sorted(rows, key=lambda r: r["date"])


def get_checkin(user_code, day):
    """The user's check-in for one day (a date), or None."""
    for row in get_checkins(user_code):
        if row["date"] == day.isoformat():
            return row
    return None


def save_checkin(user_code, day, swapped, sleep_hours, mood, normal_day,
                 screen_time=None, substances=None):
    """Save one check-in per user per day. Checking in again replaces it.

    Optional answers left blank are saved as empty cells, not zeros.
    """
    row = {
        "user_code": user_code,
        "date": day.isoformat(),
        "swapped": swapped,
        "sleep_hours": sleep_hours,
        "mood": mood,
        "normal_day": normal_day,
        "screen_time": "" if screen_time is None else screen_time,
        "substances": "" if substances is None else substances,
        "logged_at": _now(),
    }
    others = [
        r for r in _read_rows(CHECKINS_FILE)
        if not (r["user_code"] == user_code and r["date"] == row["date"])
    ]
    _write_rows(CHECKINS_FILE, CHECKIN_COLUMNS, others + [row])


def swap_days_in_last_7(user_code, today=None):
    """How many of the last 7 days (today included) had a Yes or Kinda swap.

    This is the forgiving count: a missed day doesn't reset anything to zero.
    """
    today = today or date.today()
    window = {(today - timedelta(days=i)).isoformat() for i in range(7)}
    return sum(
        1 for r in get_checkins(user_code)
        if r["date"] in window and r["swapped"] in ("Yes", "Kinda")
    )
