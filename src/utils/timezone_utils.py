import os
from datetime import datetime, timezone
from zoneinfo import ZoneInfo

APP_TIMEZONE = ZoneInfo(os.environ.get('APP_TIMEZONE', 'Europe/Rome'))


def local_now(utc_now: datetime | None = None) -> datetime:
    """Return current (or given) instant in the application timezone."""
    if utc_now is None:
        utc_now = datetime.now(timezone.utc)
    elif utc_now.tzinfo is None:
        utc_now = utc_now.replace(tzinfo=timezone.utc)
    return utc_now.astimezone(APP_TIMEZONE)
