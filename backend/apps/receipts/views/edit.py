from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db import transaction
from django.shortcuts import get_object_or_404, redirect, render

from apps.receipts.forms import ReceiptForm, ReceiptItemEditFormSet
from apps.receipts.models import Receipt


@login_required
@transaction.atomic
def receipt_edit(request, receipt_id):

    receipt = get_object_or_404(
        Receipt,
        pk=receipt_id,
        user=request.user,
    )

    if request.method == "POST":
        form = ReceiptForm(request.POST, instance=receipt)

        formset = ReceiptItemEditFormSet(
            request.POST,
            instance=receipt,
            prefix="items",
        )

        if form.is_valid() and formset.is_valid():
            form.save()
            formset.save()

            messages.success(request, "レシートを更新しました。")

            return redirect(
                "receipts:list",
                purchase_date=receipt.purchase_date.strftime("%Y-%m-%d"),
            )

    else:
        form = ReceiptForm(instance=receipt)

        formset = ReceiptItemEditFormSet(
            instance=receipt,
            prefix="items",
        )

    context = {
        "form": form,
        "formset": formset,
        "purchase_date": receipt.purchase_date,
        "category": receipt.category,
        "is_edit": True,
    }

    return render(
        request,
        "receipts/receipt_form.html",
        context,
    )
