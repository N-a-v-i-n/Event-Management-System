from datetime import datetime
import pytz

def convert_timezone(dt: datetime, from_tz: str, to_tz: str) -> datetime:
    source_tz = pytz.timezone(from_tz)
    target_tz = pytz.timezone(to_tz)
    localized_dt = source_tz.localize(dt)
    return localized_dt.astimezone(target_tz)
