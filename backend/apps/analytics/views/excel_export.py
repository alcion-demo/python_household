from datetime import datetime
from io import BytesIO

from django.contrib.auth.decorators import login_required
from django.http import HttpResponse

from apps.analytics.services.excel_export_service import (
    generate_expense_excel,
)


@login_required
def export_excel(request):
    month = request.GET.get("month")

    try:
        selected_month = datetime.strptime(month, "%Y-%m").date().replace(day=1)
    except (ValueError, TypeError):
        return HttpResponse("年月の指定が不正です", status=400)

    workbook = generate_expense_excel(
        request.user,
        selected_month,
    )

    output = BytesIO()
    workbook.save(output)
    output.seek(0)

    response = HttpResponse(
        output.getvalue(),
        content_type=(
            "application/vnd.openxmlformats-officedocument." "spreadsheetml.sheet"
        ),
    )

    response["Content-Disposition"] = (
        f"attachment; filename*=UTF-8''%E5%AE%B6%E8%A8%88%E7%B0%BF_{selected_month:%Y%m}.xlsx"
    )

    return response
