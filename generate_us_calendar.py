from datetime import date, datetime, time, timedelta
import holidays
from ics import Calendar, Event
import pytz

YEAR = 2026
TZ = pytz.timezone("America/New_York")

# NYSE / NASDAQ の休場日
us_holidays = holidays.NYSE(years=[YEAR])

# 早期終了日（13:00 ET で取引終了）
# 感謝祭の翌日とクリスマスイブ
early_close_days = {
    date(YEAR, 11, 27),  # 感謝祭翌日
    date(YEAR, 12, 24),  # クリスマスイブ
}

calendar = Calendar()

start = date(YEAR, 1, 1)
end = date(YEAR, 12, 31)


def is_market_day(d: date) -> bool:
    if d.weekday() >= 5:
        return False
    if d in us_holidays:
        return False
    return True


d = start
while d <= end:
    if is_market_day(d):
        close_time = time(13, 0) if d in early_close_days else time(16, 0)
        name = "米国株 取引（早期終了）" if d in early_close_days else "米国株 取引"

        event = Event()
        event.name = name
        event.begin = TZ.localize(datetime.combine(d, time(9, 30)))
        event.end = TZ.localize(datetime.combine(d, close_time))
        calendar.events.add(event)

    d += timedelta(days=1)

with open("us-market-calendar-2026.ics", "w", encoding="utf-8") as f:
    f.writelines(calendar.serialize_iter())
