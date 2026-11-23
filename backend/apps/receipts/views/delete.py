from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect
from django.views.decorators.http import require_POST

from apps.receipts.models import Receipt


@login_required
@require_POST
def receipt_delete(request, receipt_id):

    receipt = get_object_or_404(
        Receipt,
        pk=receipt_id,
        user=request.user,
    )

    purchase_date = receipt.purchase_date.strftime("%Y-%m-%d")

    receipt.delete()

    messages.success(request, "レシートを削除しました。")

    return redirect(
        "receipts:list",
        purchase_date=purchase_date,
    )
