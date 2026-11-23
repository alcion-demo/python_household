from datetime import date

from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse

from apps.receipts.models import Receipt


class ReceiptDeleteTest(TestCase):

    def setUp(self):
        # テストユーザーを作成
        self.user = User.objects.create_user(
            username="testuser",
            password="testpass123",
        )

        # テスト用レシートを作成
        self.receipt = Receipt.objects.create(
            user=self.user,
            store_name="テストスーパー",
            purchase_date=date(2026, 11, 22),
            category=Receipt.Category.FOOD,
            total_amount=1500,
        )

        # ログイン
        self.client.login(
            username="testuser",
            password="testpass123",
        )

    def test_receipt_delete_success(self):
        # 削除URLを取得
        url = reverse(
            "receipts:delete",
            args=[self.receipt.pk],
        )

        # POSTで削除
        response = self.client.post(url)

        # レシートが削除されていること
        self.assertFalse(Receipt.objects.filter(pk=self.receipt.pk).exists())

        # 購入日の一覧にリダイレクトされること
        self.assertRedirects(
            response,
            reverse(
                "receipts:list",
                args=["2026-11-22"],
            ),
        )

        # 成功メッセージがあること
        messages = list(response.wsgi_request._messages)
        self.assertEqual(
            str(messages[0]),
            "レシートを削除しました。",
        )

    def test_receipt_delete_rejects_get(self):
        url = reverse(
            "receipts:delete",
            args=[self.receipt.pk],
        )

        response = self.client.get(url)

        # GETは405 Method Not Allowed
        self.assertEqual(response.status_code, 405)

        # レシートが削除されていないこと
        self.assertTrue(Receipt.objects.filter(pk=self.receipt.pk).exists())

    def test_receipt_delete_requires_login(self):
        self.client.logout()

        url = reverse(
            "receipts:delete",
            args=[self.receipt.pk],
        )

        response = self.client.post(url)

        # ログイン画面へリダイレクトされること
        self.assertEqual(response.status_code, 302)

        # レシートが削除されていないこと
        self.assertTrue(Receipt.objects.filter(pk=self.receipt.pk).exists())

    def test_receipt_delete_not_found(self):
        url = reverse(
            "receipts:delete",
            args=[99999],
        )

        response = self.client.post(url)

        # 存在しないレシートなので404
        self.assertEqual(response.status_code, 404)
