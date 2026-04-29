from datetime import date, datetime, time, timedelta
import holidays
from ics import Calendar, Event

YEAR = 2026
TZ = "Asia/Tokyo"

jp_holidays = holidays.Japan(years=[YEAR])
calendar = Calendar()

start = date(YEAR, 1, 1)
end = date(YEAR, 12, 31)

def is_market_day(d: date) -> bool:
    if d.weekday() >= 5:
        return False
    if d in jp_holidays:
        return False
    if d.month == 1 and d.day <= 3:
        return False
    if d.month == 12 and d.day == 31:
        return False
    return True

d = start
while d <= end:
    if is_market_day(d):
        morning = Event()
        morning.name = "日本株 午前立会"
        morning.begin = datetime.combine(d, time(9, 0)).isoformat()
        morning.end = datetime.combine(d, time(11, 30)).isoformat()
        morning.description = "JPX/TSE morning trading session"
        calendar.events.add(morning)

        afternoon = Event()
        afternoon.name = "日本株 午後立会"
        afternoon.begin = datetime.combine(d, time(12, 30)).isoformat()
        afternoon.end = datetime.combine(d, time(15, 30)).isoformat()
        afternoon.description = "JPX/TSE afternoon trading session"
        calendar.events.add(afternoon)

    d += timedelta(days=1)

with open("jpx-market-calendar-2026.ics", "w", encoding="utf-8") as f:
    f.writelines(calendar.serialize_iter())
