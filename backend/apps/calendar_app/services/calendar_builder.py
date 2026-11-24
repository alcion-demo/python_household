import calendar
from datetime import date

MONDAY = 0
SUNDAY = 6


def build_month_calendar(year, month, first_weekday=6):
    """
    指定した年月の月間カレンダーを生成する。

    first_weekday:
        0 = 月曜日始まり
        6 = 日曜日始まり
    """
    cal = calendar.Calendar(firstweekday=first_weekday)

    weeks = cal.monthdatescalendar(year, month)

    today = date.today()

    return [
        [
            {
                "date": day,
                "day": day.day,
                "weekday": day.weekday(),
                "is_current_month": day.month == month,
                "is_today": day == today,
            }
            for day in week
        ]
        for week in weeks
    ]
