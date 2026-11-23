from django.contrib.auth.decorators import login_required
from django.http import Http404
from django.shortcuts import render
from django.utils.dateparse import parse_date

from apps.receipts.models import Receipt

CATEGORY_ICONS = {
    "food": "mdi:food-apple",
    "daily_goods": "mdi:basket",
    "transportation": "mdi:train",
    "utilities": "mdi:lightning-bolt",
    "communication": "mdi:cellphone",
}


@login_required
def receipt_list(request, purchase_date):

    # URLの日付を検証
    purchase_date = parse_date(purchase_date)

    if not purchase_date:
        raise Http404("指定された日付が正しくありません。")

    # カテゴリ選択
    category = request.GET.get("category", "")

    valid_categories = [choice[0] for choice in Receipt.Category.choices]

    if category not in valid_categories:
        category = ""

    # 指定日のレシートを取得
    receipts = Receipt.objects.filter(
        user=request.user,
        purchase_date=purchase_date,
    ).prefetch_related("items")

    # カテゴリ絞り込み
    if category:
        receipts = receipts.filter(category=category)

    # アイコン情報を付加
    for receipt in receipts:
        receipt.category_icon = CATEGORY_ICONS.get(receipt.category, "mdi:receipt")

    context = {
        "purchase_date": purchase_date,
        "receipts": receipts,
        "categories": Receipt.Category.choices,
        "selected_category": category,
        "category_icons": CATEGORY_ICONS,
    }

    return render(
        request,
        "receipts/receipt_list.html",
        context,
    )
