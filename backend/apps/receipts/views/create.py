from django.shortcuts import render, redirect
from django.contrib import messages
from django.utils.dateparse import parse_date
from django.views.decorators.http import require_http_methods
from django.contrib.auth.decorators import login_required

from apps.receipts.forms import ReceiptForm, ReceiptItemFormSet
from apps.receipts.models import Receipt


@login_required
@require_http_methods(["GET", "POST"])
def receipt_create(request):

    # GETまたはPOSTから購入日・カテゴリを取得
    purchase_date = parse_date(
        request.POST.get("purchase_date") or request.GET.get("date", "")
    )

    category = request.POST.get("category") or request.GET.get("category", "")

    # カテゴリの妥当性確認
    valid_categories = [choice[0] for choice in Receipt.Category.choices]

    if not purchase_date or category not in valid_categories:
        messages.error(request, "購入日またはカテゴリが正しくありません。")
        return redirect("analytics:dashboard")

    if request.method == "POST":

        form = ReceiptForm(request.POST)
        formset = ReceiptItemFormSet(request.POST)

        if form.is_valid() and formset.is_valid():

            receipt = form.save(commit=False)
            receipt.user = request.user
            receipt.purchase_date = purchase_date
            receipt.category = category
            receipt.save()

            formset.instance = receipt
            formset.save()

            messages.success(request, "レシートを登録しました。")

            # 登録した日付のレシート一覧へ戻る
            return redirect(
                "receipts:list",
                purchase_date=purchase_date.strftime("%Y-%m-%d"),
            )

    else:
        form = ReceiptForm()
        formset = ReceiptItemFormSet()

    context = {
        "form": form,
        "formset": formset,
        "purchase_date": purchase_date,
        "category": category,
    }

    return render(
        request,
        "receipts/receipt_form.html",
        context,
    )
