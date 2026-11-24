from datetime import date
from io import BytesIO

from django.contrib.auth import get_user_model
from django.test import TestCase
from openpyxl import load_workbook

from apps.receipts.models import Receipt, ReceiptItem
from apps.analytics.services.excel_export_service import (
    generate_expense_excel,
)

User = get_user_model()


class ExpenseExcelServiceTest(TestCase):

    def setUp(self):
        self.user = User.objects.create_user(
            username="testuser",
            password="testpass123",
        )

        self.other_user = User.objects.create_user(
            username="otheruser",
            password="testpass123",
        )

        self.month = date(2026, 11, 1)

    def create_receipt(
        self,
        category,
        purchase_date,
        total_amount,
        store_name="テスト店舗",
        user=None,
    ):
        return Receipt.objects.create(
            user=user or self.user,
            category=category,
            purchase_date=purchase_date,
            total_amount=total_amount,
            store_name=store_name,
        )

    def load_excel(self):
        workbook = generate_expense_excel(
            self.user,
            self.month,
        )

        output = BytesIO()
        workbook.save(output)
        output.seek(0)

        return load_workbook(output)

    def test_sheet_name(self):
        workbook = self.load_excel()

        self.assertEqual(
            workbook.active.title,
            "支出明細",
        )

    def test_monthly_category_totals(self):
        self.create_receipt(
            Receipt.Category.FOOD,
            date(2026, 11, 10),
            1000,
        )

        self.create_receipt(
            Receipt.Category.DAILY_GOODS,
            date(2026, 11, 12),
            2000,
        )

        workbook = self.load_excel()
        sheet = workbook.active

        self.assertEqual(sheet["B4"].value, 1000)
        self.assertEqual(sheet["D4"].value, 2000)
        self.assertEqual(sheet["L4"].value, 3000)

    def test_item_details(self):
        receipt = self.create_receipt(
            Receipt.Category.FOOD,
            date(2026, 11, 10),
            267,
        )

        ReceiptItem.objects.create(
            receipt=receipt,
            product_name="豆腐",
            quantity=3,
            unit_price=89,
        )

        workbook = self.load_excel()
        sheet = workbook.active

        self.assertEqual(sheet["D7"].value, "豆腐")
        self.assertEqual(sheet["E7"].value, 3)
        self.assertEqual(sheet["F7"].value, 89)
        self.assertEqual(sheet["G7"].value, 267)

    def test_other_user_receipts_are_excluded(self):
        self.create_receipt(
            Receipt.Category.FOOD,
            date(2026, 11, 10),
            1000,
            user=self.other_user,
        )

        workbook = self.load_excel()
        sheet = workbook.active

        self.assertEqual(sheet["L4"].value, 0)

    def test_next_month_receipt_is_excluded(self):
        self.create_receipt(
            Receipt.Category.FOOD,
            date(2026, 12, 1),
            5000,
        )

        workbook = self.load_excel()
        sheet = workbook.active

        self.assertEqual(sheet["L4"].value, 0)

    def test_empty_month_generates_excel(self):
        workbook = self.load_excel()
        sheet = workbook.active

        self.assertEqual(sheet["A1"].value, "家計簿 支出明細")
        self.assertEqual(sheet["L4"].value, 0)
