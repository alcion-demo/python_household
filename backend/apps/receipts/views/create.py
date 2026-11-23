from django.shortcuts import render, redirect
from django.contrib import messages
from django.utils.dateparse import parse_date
from django.views.decorators.http import require_http_methods

from apps.receipts.forms import ReceiptForm, ReceiptItemFormSet
from apps.receipts.models import Receipt
from django.contrib.auth.decorators import login_required


@login_required
@require_http_methods(["GET", "POST"])
def receipt_create(request):

    # URLから購入日とカテゴリを取得
    purchase_date = parse_date(request.GET.get("date", ""))
    category = request.GET.get("category", "")

    # カテゴリが正しいか確認
    valid_categories = [choice[0] for choice in Receipt.Category.choices]

    if not purchase_date or category not in valid_categories:
        messages.error(request, "購入日またはカテゴリが正しくありません。")
        return redirect("analytics:dashboard")

    if request.method == "POST":

        form = ReceiptForm(request.POST)
        formset = ReceiptItemFormSet(request.POST)

        if form.is_valid() and formset.is_valid():

            # レシート本体を保存
            # フォームの入力内容からReceiptオブジェクトを作るけれど、まだDBには保存しない
            receipt = form.save(commit=False)
            receipt.user = request.user
            receipt.purchase_date = purchase_date
            receipt.category = category
            receipt.save()

            # 商品明細を保存
            formset.instance = receipt
            formset.save()

            messages.success(request, "レシートを登録しました。")

            return redirect("analytics:dashboard")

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


@require_http_methods(["POST"])
def receipt_item_add(request):

    formset = ReceiptItemFormSet(
        request.POST,
        prefix="items",
    )

    total_forms = int(request.POST.get("items-TOTAL_FORMS", 1))

    # 新しいフォームを生成
    item_form = formset.empty_form

    context = {
        "item_form": item_form,
        "form_number": total_forms + 1,
        "form_index": total_forms,
        "empty_form": formset.empty_form,
    }

    return render(
        request,
        "receipts/partials/receipt_item_add.html",
        context,
    )
