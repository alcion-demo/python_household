from datetime import date, datetime, timedelta

from django.contrib.auth.decorators import login_required
from django.shortcuts import render
from django.utils import timezone


@login_required
def dashboard(request):
    # 現在の年月を取得
    today = timezone.localdate()

    # URLパラメータから年月を取得
    month_param = request.GET.get("month")

    try:
        if month_param:
            selected_month = datetime.strptime(month_param, "%Y-%m").date()
        else:
            selected_month = today.replace(day=1)

    except ValueError:
        selected_month = today.replace(day=1)

    # 選択月の初日
    selected_month = selected_month.replace(day=1)

    # 前月・次月を計算
    previous_month = selected_month - timedelta(days=1)

    next_month = (selected_month.replace(day=28) + timedelta(days=4)).replace(day=1)

    context = {
        "selected_month": selected_month,
        "previous_month": previous_month,
        "next_month": next_month,
        "is_current_month": (
            selected_month.year == today.year and selected_month.month == today.month
        ),
    }

    return render(request, "analytics/dashboard.html", context)
