from datetime import timedelta

from openpyxl import Workbook
from openpyxl.styles import (
    Font,
    PatternFill,
    Border,
    Side,
    Alignment,
)
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.page import PageMargins

from apps.receipts.models import Receipt


def generate_expense_excel(user, selected_month):
    next_month = (selected_month.replace(day=28) + timedelta(days=4)).replace(day=1)

    receipts = list(
        Receipt.objects.filter(
            user=user,
            purchase_date__gte=selected_month,
            purchase_date__lt=next_month,
        )
        .prefetch_related("items")
        .order_by("purchase_date", "id")
    )

    workbook = Workbook()
    sheet = workbook.active
    sheet.title = "支出明細"

    # 基本スタイル
    thin_border = Border(
        left=Side(style="thin"),
        right=Side(style="thin"),
        top=Side(style="thin"),
        bottom=Side(style="thin"),
    )

    blue_fill = PatternFill(
        fill_type="solid",
        fgColor="D9EAF7",
    )

    # ① タイトル
    sheet.merge_cells("A1:L1")
    sheet["A1"] = "家計簿 支出明細"
    sheet["A1"].font = Font(bold=True, size=16)
    sheet["A1"].alignment = Alignment(vertical="center")
    sheet.row_dimensions[1].height = 28

    # ② 対象年月
    sheet.merge_cells("A2:L2")
    sheet["A2"] = selected_month.strftime("%Y年%m月")
    sheet["A2"].font = Font(bold=True, size=12)

    # ③ 月間集計
    category_labels = dict(Receipt.Category.choices)

    totals = {value: 0 for value, label in Receipt.Category.choices}

    for receipt in receipts:
        totals[receipt.category] = totals.get(receipt.category, 0) + int(
            receipt.total_amount or 0
        )

    category_order = [
        ("food", "食費"),
        ("daily_goods", "日用品費"),
        ("transportation", "交通費"),
        ("utility", "光熱費"),
        ("communication", "通信費"),
    ]

    grand_total = sum(totals.values())

    for index, (category, label) in enumerate(category_order):
        col = index * 2 + 1

        sheet.cell(row=4, column=col, value=label)
        sheet.cell(
            row=4,
            column=col + 1,
            value=totals.get(category, 0),
        )

        sheet.cell(row=4, column=col).font = Font(bold=True)
        sheet.cell(row=4, column=col + 1).number_format = "#,##0"

    sheet["K4"] = "総支出"
    sheet["L4"] = grand_total
    sheet["K4"].font = Font(bold=True)
    sheet["L4"].font = Font(bold=True)
    sheet["L4"].number_format = "#,##0"

    # ④ 明細ヘッダー
    header_row = 6

    headers = [
        "購入日",
        "カテゴリ",
        "店名",
        "商品名",
        "数量",
        "単価",
        "明細金額",
    ]

    for col, header in enumerate(headers, 1):
        cell = sheet.cell(
            row=header_row,
            column=col,
            value=header,
        )
        cell.font = Font(bold=True)
        cell.fill = blue_fill
        cell.border = thin_border
        cell.alignment = Alignment(horizontal="center")

    # ⑤ レシートごとの明細
    row = header_row + 1

    for receipt in receipts:
        receipt_subtotal = 0

        items = list(receipt.items.all())

        for item in items:
            quantity = item.quantity
            unit_price = item.unit_price
            line_total = quantity * unit_price

            receipt_subtotal += line_total

            values = [
                receipt.purchase_date.strftime("%Y-%m-%d"),
                category_labels.get(
                    receipt.category,
                    receipt.category,
                ),
                receipt.store_name or "",
                item.product_name,
                quantity,
                unit_price,
                line_total,
            ]

            for col, value in enumerate(values, 1):
                sheet.cell(row=row, column=col, value=value)

            row += 1

        # 明細小計
        sheet.cell(row=row, column=6, value="明細小計")
        sheet.cell(row=row, column=7, value=receipt_subtotal)
        row += 1

        # レシート合計
        receipt_total = int(receipt.total_amount or 0)

        sheet.cell(row=row, column=6, value="レシート合計")
        sheet.cell(row=row, column=7, value=receipt_total)
        row += 1

        # 差額
        difference = receipt_total - receipt_subtotal

        sheet.cell(row=row, column=6, value="差額")
        sheet.cell(row=row, column=7, value=difference)

        if difference != 0:
            for col in (6, 7):
                sheet.cell(row=row, column=col).font = Font(
                    bold=True,
                    color="FF0000",
                )

        row += 1

    # ⑥ 列幅
    widths = {
        "A": 15,
        "B": 16,
        "C": 22,
        "D": 30,
        "E": 10,
        "F": 14,
        "G": 16,
        "H": 12,
        "I": 12,
        "J": 12,
        "K": 12,
        "L": 14,
    }

    for column, width in widths.items():
        sheet.column_dimensions[column].width = width

    # ⑦ 金額の表示形式
    for current_row in range(header_row + 1, row):
        for col in (5, 6, 7):
            sheet.cell(
                row=current_row,
                column=col,
            ).number_format = "#,##0;[Red]-#,##0"

    # 月間集計の金額
    for col in (2, 4, 6, 8, 10, 12):
        sheet.cell(row=4, column=col).number_format = "#,##0"

    # ⑧ 明細の罫線
    for current_row in range(header_row, row):
        for col in range(1, 8):
            sheet.cell(
                row=current_row,
                column=col,
            ).border = thin_border

    # ⑨ 配置
    for current_row in range(1, row):
        for col in range(1, 13):
            sheet.cell(
                row=current_row,
                column=col,
            ).alignment = Alignment(
                vertical="center",
            )

    # タイトルと集計の配置を整える
    sheet["A1"].alignment = Alignment(vertical="center")
    sheet["A2"].alignment = Alignment(vertical="center")

    # ⑩ 印刷設定
    sheet.page_setup.orientation = "landscape"
    sheet.page_setup.paperSize = sheet.PAPERSIZE_A4
    sheet.page_setup.fitToWidth = 1
    sheet.page_setup.fitToHeight = 0
    sheet.sheet_properties.pageSetUpPr.fitToPage = True

    sheet.page_margins = PageMargins(
        left=0.25,
        right=0.25,
        top=0.5,
        bottom=0.5,
        header=0.2,
        footer=0.2,
    )

    # ⑪ ウィンドウ枠固定
    sheet.freeze_panes = "A7"

    return workbook
