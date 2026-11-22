from django.shortcuts import render
from django.views.decorators.http import require_GET

from apps.receipts.forms import ReceiptItemFormSet


@require_GET
def receipt_item_empty(request):

    formset = ReceiptItemFormSet(prefix="items")

    context = {
        "empty_form": formset.empty_form,
    }

    return render(
        request,
        "receipts/partials/receipt_item_empty.html",
        context,
    )
