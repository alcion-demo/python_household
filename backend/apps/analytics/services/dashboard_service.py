import calendar
from datetime import timedelta

from django.db.models import Sum
from django.db.models.functions import TruncMonth

from apps.receipts.models import Receipt


def get_dashboard_data(user, selected_month):
    """指定月のダッシュボード集計データを取得する。"""

    next_month = (selected_month.replace(day=28) + timedelta(days=4)).replace(day=1)

    # 対象月のレシート
    monthly_receipts = Receipt.objects.filter(
        user=user,
        purchase_date__gte=selected_month,
        purchase_date__lt=next_month,
    )

    # ① カテゴリ別集計
    category_totals = {
        item["category"]: item["total"] or 0
        for item in monthly_receipts.values("category").annotate(
            total=Sum("total_amount")
        )
    }

    categories = [
        {
            "value": value,
            "label": label,
            "amount": category_totals.get(value, 0),
        }
        for value, label in Receipt.Category.choices
    ]

    monthly_total = monthly_receipts.aggregate(total=Sum("total_amount"))["total"] or 0

    # ② 日別・カテゴリ別集計
    daily_totals = (
        monthly_receipts.values("purchase_date", "category")
        .annotate(total=Sum("total_amount"))
        .order_by("purchase_date")
    )

    # 日付ごと・カテゴリごとの集計を格納
    daily_map = {}

    for item in daily_totals:
        day = item["purchase_date"].day
        category = item["category"]

        if day not in daily_map:
            daily_map[day] = {}

        daily_map[day][category] = item["total"]

    # 月内の全日付を生成
    last_day = calendar.monthrange(selected_month.year, selected_month.month)[1]

    daily_data = []

    for day in range(1, last_day + 1):
        row = {
            "day": selected_month.replace(day=day).strftime("%Y-%m-%d"),
        }

        for value, label in Receipt.Category.choices:
            row[value] = daily_map.get(day, {}).get(value, 0)

        # 全カテゴリ合計
        row["total"] = sum(row[value] for value, label in Receipt.Category.choices)

        daily_data.append(row)

    # ③ 過去6か月の月別・カテゴリ別集計
    six_months_ago = selected_month

    for _ in range(5):
        six_months_ago = (six_months_ago - timedelta(days=1)).replace(day=1)

    historical_receipts = Receipt.objects.filter(
        user=user,
        purchase_date__gte=six_months_ago,
        purchase_date__lt=next_month,
    )

    # 月別・カテゴリ別の支出を集計
    monthly_category_data = (
        historical_receipts.annotate(month=TruncMonth("purchase_date"))
        .values("month", "category")
        .annotate(total=Sum("total_amount"))
        .order_by("month")
    )

    # 集計結果を辞書に格納
    monthly_category_map = {}

    for item in monthly_category_data:
        month_key = item["month"].strftime("%Y-%m")
        category = item["category"]

        if month_key not in monthly_category_map:
            monthly_category_map[month_key] = {}

        monthly_category_map[month_key][category] = item["total"] or 0

    # 月別合計も作成
    monthly_trend = []
    current = six_months_ago

    for _ in range(6):
        key = current.strftime("%Y-%m")

        category_amounts = {
            value: monthly_category_map.get(key, {}).get(value, 0)
            for value, label in Receipt.Category.choices
        }

        monthly_trend.append(
            {
                "month": key,
                "total": sum(category_amounts.values()),
                "category_totals": category_amounts,
            }
        )

        current = (current.replace(day=28) + timedelta(days=4)).replace(day=1)

    return {
        "categories": categories,
        "monthly_total": monthly_total,
        "daily_data": daily_data,
        "monthly_trend": monthly_trend,
        "receipt_count": monthly_receipts.count(),
    }
