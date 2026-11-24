import jpholiday
from datetime import datetime, timedelta

from django.contrib.auth.decorators import login_required
from django.shortcuts import render
from django.utils import timezone

from apps.calendar_app.services.calendar_builder import (
    build_month_calendar,
)
from apps.receipts.models import Receipt


@login_required
def calendar_view(request):
    today = timezone.localdate()

    month_param = request.GET.get("month")

    try:
        if month_param:
            selected_month = datetime.strptime(month_param, "%Y-%m").date()
        else:
            selected_month = today.replace(day=1)

    except ValueError:
        selected_month = today.replace(day=1)

    selected_month = selected_month.replace(day=1)

    previous_month = selected_month - timedelta(days=1)

    next_month = (selected_month.replace(day=28) + timedelta(days=4)).replace(day=1)

    WEEK_START_CHOICES = {
        "monday": 0,
        "sunday": 6,
    }

    start_param = request.GET.get("start", "sunday")

    first_weekday = WEEK_START_CHOICES.get(
        start_param,
        WEEK_START_CHOICES["sunday"],
    )

    weeks = build_month_calendar(
        selected_month.year,
        selected_month.month,
        first_weekday=int(first_weekday),
    )

    # 日本の祝日情報を各日に追加
    for week in weeks:
        for day in week:
            day["holiday_name"] = jpholiday.is_holiday_name(day["date"])

    # 選択月のレシートがある日付を取得
    receipt_dates = set(
        Receipt.objects.filter(
            user=request.user,
            purchase_date__year=selected_month.year,
            purchase_date__month=selected_month.month,
        )
        .values_list("purchase_date", flat=True)
        .distinct()
    )

    # 各日付に購入履歴の有無を追加
    for week in weeks:
        for day in week:
            day["has_receipts"] = day["date"] in receipt_dates

    context = {
        "selected_month": selected_month,
        "previous_month": previous_month,
        "next_month": next_month,
        "weeks": weeks,
        "first_weekday": first_weekday,
        "is_current_month": (
            selected_month.year == today.year and selected_month.month == today.month
        ),
    }

    return render(
        request,
        "calendar_app/calendar.html",
        context,
    )
