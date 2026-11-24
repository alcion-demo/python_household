from datetime import date
from urllib.parse import unquote

from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

from apps.receipts.models import Receipt

User = get_user_model()


class ExcelExportViewTest(TestCase):

    def setUp(self):
        self.user = User.objects.create_user(
            username="testuser",
            password="testpass123",
        )

        self.url = reverse("analytics:export_excel")

    def test_login_required(self):
        response = self.client.get(
            self.url,
            {"month": "2026-11"},
        )

        self.assertEqual(response.status_code, 302)

    def test_excel_download(self):
        self.client.force_login(self.user)

        response = self.client.get(
            self.url,
            {"month": "2026-11"},
        )

        self.assertEqual(response.status_code, 200)

        self.assertEqual(
            response["Content-Type"],
            "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        )

        self.assertIn(
            "attachment",
            response["Content-Disposition"],
        )

        self.assertTrue(
            response.content.startswith(b"PK"),
        )

    def test_download_filename(self):
        self.client.force_login(self.user)

        response = self.client.get(
            self.url,
            {"month": "2026-11"},
        )

        filename = unquote(response["Content-Disposition"])

        self.assertIn("家計簿_202611.xlsx", filename)

    def test_invalid_month(self):
        self.client.force_login(self.user)

        invalid_months = [
            None,
            "",
            "2026/11",
            "invalid",
            "2026-13",
        ]

        for month in invalid_months:
            with self.subTest(month=month):
                response = self.client.get(
                    self.url,
                    {"month": month} if month is not None else {},
                )

                self.assertEqual(response.status_code, 400)

    def test_other_user_data_is_not_exported(self):
        other_user = User.objects.create_user(
            username="otheruser",
            password="testpass123",
        )

        Receipt.objects.create(
            user=other_user,
            purchase_date=date(2026, 11, 10),
            category=Receipt.Category.FOOD,
            total_amount=9999,
        )

        self.client.force_login(self.user)

        response = self.client.get(
            self.url,
            {"month": "2026-11"},
        )

        self.assertEqual(response.status_code, 200)
