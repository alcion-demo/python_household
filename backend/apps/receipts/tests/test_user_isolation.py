from datetime import date

from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse

from apps.receipts.models import Receipt, ReceiptItem


class ReceiptUserIsolationTest(TestCase):

    def setUp(self):
        # ユーザーA
        self.user_a = User.objects.create_user(
            username="user_a",
            password="password123",
        )

        # ユーザーB
        self.user_b = User.objects.create_user(
            username="user_b",
            password="password123",
        )

        # ユーザーAのレシート
        self.receipt_a = Receipt.objects.create(
            user=self.user_a,
            store_name="Aスーパー",
            purchase_date=date(2026, 11, 22),
            category=Receipt.Category.FOOD,
            total_amount=1000,
        )

        # ユーザーBのレシート
        self.receipt_b = Receipt.objects.create(
            user=self.user_b,
            store_name="Bスーパー",
            purchase_date=date(2026, 11, 22),
            category=Receipt.Category.FOOD,
            total_amount=2000,
        )

        # ユーザーAの日用品レシート
        self.receipt_a_daily = Receipt.objects.create(
            user=self.user_a,
            store_name="Aドラッグストア",
            purchase_date=date(2026, 11, 22),
            category=Receipt.Category.DAILY_GOODS,
            total_amount=500,
        )

        # ユーザーBの日用品レシート
        self.receipt_b_daily = Receipt.objects.create(
            user=self.user_b,
            store_name="Bドラッグストア",
            purchase_date=date(2026, 11, 22),
            category=Receipt.Category.DAILY_GOODS,
            total_amount=800,
        )

        self.item_a = ReceiptItem.objects.create(
            receipt=self.receipt_a,
            product_name="元の商品",
            quantity=1,
            unit_price=1000,
        )

        self.item_a_second = ReceiptItem.objects.create(
            receipt=self.receipt_a,
            product_name="2番目の商品",
            quantity=1,
            unit_price=500,
        )

        self.item_b = ReceiptItem.objects.create(
            receipt=self.receipt_b,
            product_name="Bの商品",
            quantity=1,
            unit_price=2000,
        )

    def test_user_cannot_see_other_users_receipts(self):
        self.client.login(
            username="user_a",
            password="password123",
        )

        url = reverse(
            "receipts:list",
            args=["2026-11-22"],
        )

        response = self.client.get(url)

        self.assertEqual(response.status_code, 200)

        receipts = response.context["receipts"]

        self.assertIn(self.receipt_a, receipts)
        self.assertNotIn(self.receipt_b, receipts)

    def test_user_cannot_edit_other_users_receipt(self):
        self.client.login(
            username="user_a",
            password="password123",
        )

        url = reverse(
            "receipts:edit",
            args=[self.receipt_b.pk],
        )

        response = self.client.get(url)

        self.assertEqual(response.status_code, 404)

    def test_user_cannot_delete_other_users_receipt(self):
        self.client.login(
            username="user_a",
            password="password123",
        )

        url = reverse(
            "receipts:delete",
            args=[self.receipt_b.pk],
        )

        response = self.client.post(url)

        self.assertEqual(response.status_code, 404)

        self.assertTrue(Receipt.objects.filter(pk=self.receipt_b.pk).exists())

    def test_created_receipt_belongs_to_logged_in_user(self):
        self.client.login(
            username="user_a",
            password="password123",
        )

        url = reverse("receipts:create")

        response = self.client.post(
            url + "?date=2026-11-23&category=food",
            {
                "store_name": "新規テストスーパー",
                "total_amount": 3000,
                "memo": "所有者テスト",
                "items-TOTAL_FORMS": "1",
                "items-INITIAL_FORMS": "0",
                "items-MIN_NUM_FORMS": "0",
                "items-MAX_NUM_FORMS": "1000",
                "items-0-product_name": "テスト商品",
                "items-0-quantity": "1",
                "items-0-unit_price": "3000",
            },
        )

        self.assertEqual(response.status_code, 302)

        receipt = Receipt.objects.get(store_name="新規テストスーパー")

        self.assertEqual(receipt.user, self.user_a)

    def test_anonymous_user_cannot_access_receipt_list(self):
        url = reverse(
            "receipts:list",
            args=["2026-11-22"],
        )

        response = self.client.get(url)

        self.assertRedirects(
            response,
            f"/accounts/login/?next={url}",
        )

    def test_anonymous_user_cannot_access_receipt_create(self):
        url = reverse("receipts:create")

        response = self.client.get(url + "?date=2026-11-23&category=food")

        self.assertRedirects(
            response,
            f"/accounts/login/?next={url}%3Fdate%3D2026-11-23%26category%3Dfood",
        )

    def test_anonymous_user_cannot_access_receipt_edit(self):
        url = reverse(
            "receipts:edit",
            args=[self.receipt_a.pk],
        )

        response = self.client.get(url)

        self.assertRedirects(
            response,
            f"/accounts/login/?next={url}",
        )

    def test_category_filter_only_shows_own_receipts(self):
        self.client.login(
            username="user_a",
            password="password123",
        )

        url = reverse(
            "receipts:list",
            args=["2026-11-22"],
        )

        response = self.client.get(
            url,
            {"category": "daily_goods"},
        )

        self.assertEqual(response.status_code, 200)

        receipts = response.context["receipts"]

        # Aの日用品だけ表示される
        self.assertIn(self.receipt_a_daily, receipts)

        # Bの日用品は表示されない
        self.assertNotIn(self.receipt_b_daily, receipts)

        # Aの食費も表示されない
        self.assertNotIn(self.receipt_a, receipts)

    def test_user_can_edit_own_receipt(self):
        self.client.login(
            username="user_a",
            password="password123",
        )

        url = reverse(
            "receipts:edit",
            args=[self.receipt_a.pk],
        )

        response = self.client.get(url)

        self.assertEqual(response.status_code, 200)

    def test_user_can_update_own_receipt(self):
        self.client.login(
            username="user_a",
            password="password123",
        )

        url = reverse(
            "receipts:edit",
            args=[self.receipt_a.pk],
        )

        response = self.client.post(
            url,
            {
                # ReceiptForm
                "store_name": "更新後スーパー",
                "total_amount": "1500",
                "memo": "更新テスト",
                # FormSet管理データ
                "items-TOTAL_FORMS": "1",
                "items-INITIAL_FORMS": "1",
                "items-MIN_NUM_FORMS": "0",
                "items-MAX_NUM_FORMS": "1000",
                # 既存の商品明細
                "items-0-id": str(self.item_a.pk),
                "items-0-product_name": "更新後の商品",
                "items-0-quantity": "2",
                "items-0-unit_price": "750",
            },
        )

        self.assertEqual(response.status_code, 302)

        self.receipt_a.refresh_from_db()
        self.item_a.refresh_from_db()

        # レシート本体の更新確認
        self.assertEqual(
            self.receipt_a.store_name,
            "更新後スーパー",
        )

        self.assertEqual(
            self.receipt_a.total_amount,
            1500,
        )

        self.assertEqual(
            self.receipt_a.memo,
            "更新テスト",
        )

        # 商品明細の更新確認
        self.assertEqual(
            self.item_a.product_name,
            "更新後の商品",
        )

        self.assertEqual(
            self.item_a.quantity,
            2,
        )

        self.assertEqual(
            self.item_a.unit_price,
            750,
        )

    def test_user_can_delete_own_receipt(self):
        self.client.login(
            username="user_a",
            password="password123",
        )

        url = reverse(
            "receipts:delete",
            args=[self.receipt_a.pk],
        )

        response = self.client.post(url)

        self.assertEqual(response.status_code, 302)

        self.assertFalse(Receipt.objects.filter(pk=self.receipt_a.pk).exists())

    def test_user_cannot_delete_all_receipt_items(self):
        self.client.login(
            username="user_a",
            password="password123",
        )

        url = reverse(
            "receipts:edit",
            args=[self.receipt_a.pk],
        )

        response = self.client.post(
            url,
            {
                # ReceiptForm
                "store_name": self.receipt_a.store_name,
                "total_amount": self.receipt_a.total_amount,
                "memo": self.receipt_a.memo,
                # FormSet管理データ
                "items-TOTAL_FORMS": "1",
                "items-INITIAL_FORMS": "1",
                "items-MIN_NUM_FORMS": "0",
                "items-MAX_NUM_FORMS": "1000",
                # 既存の商品明細を削除
                "items-0-id": str(self.item_a.pk),
                "items-0-product_name": self.item_a.product_name,
                "items-0-quantity": self.item_a.quantity,
                "items-0-unit_price": self.item_a.unit_price,
                "items-0-DELETE": "on",
            },
        )

        # バリデーションエラーで編集画面に戻る
        self.assertEqual(response.status_code, 200)

        # 商品明細が削除されていないこと
        self.assertTrue(ReceiptItem.objects.filter(pk=self.item_a.pk).exists())

    def test_user_can_delete_one_receipt_item(self):
        self.client.login(
            username="user_a",
            password="password123",
        )

        url = reverse(
            "receipts:edit",
            args=[self.receipt_a.pk],
        )

        response = self.client.post(
            url,
            {
                "store_name": self.receipt_a.store_name,
                "total_amount": self.receipt_a.total_amount,
                "memo": self.receipt_a.memo,
                "items-TOTAL_FORMS": "2",
                "items-INITIAL_FORMS": "2",
                "items-MIN_NUM_FORMS": "0",
                "items-MAX_NUM_FORMS": "1000",
                # 1件目は削除しない
                "items-0-id": str(self.item_a.pk),
                "items-0-product_name": self.item_a.product_name,
                "items-0-quantity": self.item_a.quantity,
                "items-0-unit_price": self.item_a.unit_price,
                # 2件目だけ削除
                "items-1-id": str(self.item_a_second.pk),
                "items-1-product_name": self.item_a_second.product_name,
                "items-1-quantity": self.item_a_second.quantity,
                "items-1-unit_price": self.item_a_second.unit_price,
                "items-1-DELETE": "on",
            },
        )

        self.assertEqual(response.status_code, 302)

        self.assertTrue(ReceiptItem.objects.filter(pk=self.item_a.pk).exists())

        self.assertFalse(ReceiptItem.objects.filter(pk=self.item_a_second.pk).exists())

    def test_user_cannot_update_other_users_receipt_item(self):
        self.client.login(
            username="user_a",
            password="password123",
        )

        url = reverse(
            "receipts:edit",
            args=[self.receipt_a.pk],
        )

        response = self.client.post(
            url,
            {
                "store_name": self.receipt_a.store_name,
                "total_amount": self.receipt_a.total_amount,
                "memo": self.receipt_a.memo,
                "items-TOTAL_FORMS": "1",
                "items-INITIAL_FORMS": "1",
                "items-MIN_NUM_FORMS": "0",
                "items-MAX_NUM_FORMS": "1000",
                # Bの明細IDを不正に指定
                "items-0-id": str(self.item_b.pk),
                "items-0-product_name": "不正な変更",
                "items-0-quantity": "99",
                "items-0-unit_price": "99999",
            },
        )

        # 保存処理が成功して一覧画面へリダイレクト
        self.assertEqual(response.status_code, 302)

        # Bの商品明細を再取得
        self.item_b.refresh_from_db()

        # Bの商品名が変更されていない
        self.assertEqual(
            self.item_b.product_name,
            "Bの商品",
        )

        # Bの数量も変更されていない
        self.assertEqual(
            self.item_b.quantity,
            1,
        )

        # Bの単価も変更されていない
        self.assertEqual(
            self.item_b.unit_price,
            2000,
        )

        # Bの商品明細がAのレシートに移動していない
        self.assertFalse(
            ReceiptItem.objects.filter(
                receipt=self.receipt_a,
                pk=self.item_b.pk,
            ).exists()
        )

    def test_anonymous_user_cannot_delete_receipt(self):
        url = reverse(
            "receipts:delete",
            args=[self.receipt_a.pk],
        )

        response = self.client.post(url)

        self.assertRedirects(
            response,
            f"/accounts/login/?next={url}",
        )

        self.assertTrue(Receipt.objects.filter(pk=self.receipt_a.pk).exists())

    def test_user_cannot_create_receipt_without_items(self):
        self.client.login(
            username="user_a",
            password="password123",
        )

        url = reverse("receipts:create")

        response = self.client.post(
            url + "?date=2026-11-23&category=food",
            {
                "store_name": "明細なしスーパー",
                "total_amount": 1000,
                "memo": "明細なしテスト",
                "items-TOTAL_FORMS": "1",
                "items-INITIAL_FORMS": "0",
                "items-MIN_NUM_FORMS": "0",
                "items-MAX_NUM_FORMS": "1000",
                "items-0-product_name": "",
                "items-0-quantity": "",
                "items-0-unit_price": "",
            },
        )

        self.assertEqual(response.status_code, 200)

        self.assertFalse(
            Receipt.objects.filter(
                store_name="明細なしスーパー",
                user=self.user_a,
            ).exists()
        )

    def test_user_cannot_create_receipt_with_incomplete_item(self):
        self.client.login(
            username="user_a",
            password="password123",
        )

        url = reverse("receipts:create")

        response = self.client.post(
            url + "?date=2026-11-23&category=food",
            {
                "store_name": "入力不備スーパー",
                "total_amount": 1000,
                "memo": "入力不備テスト",
                "items-TOTAL_FORMS": "1",
                "items-INITIAL_FORMS": "0",
                "items-MIN_NUM_FORMS": "0",
                "items-MAX_NUM_FORMS": "1000",
                "items-0-product_name": "テスト商品",
                "items-0-quantity": "",
                "items-0-unit_price": "",
            },
        )

        self.assertEqual(response.status_code, 200)

        self.assertFalse(
            Receipt.objects.filter(
                store_name="入力不備スーパー",
                user=self.user_a,
            ).exists()
        )

    def test_user_cannot_create_receipt_with_zero_quantity(self):
        self.client.login(
            username="user_a",
            password="password123",
        )

        url = reverse("receipts:create")

        response = self.client.post(
            url + "?date=2026-11-23&category=food",
            {
                "store_name": "数量ゼロスーパー",
                "total_amount": 1000,
                "memo": "数量チェック",
                "items-TOTAL_FORMS": "1",
                "items-INITIAL_FORMS": "0",
                "items-MIN_NUM_FORMS": "0",
                "items-MAX_NUM_FORMS": "1000",
                "items-0-product_name": "テスト商品",
                "items-0-quantity": "0",
                "items-0-unit_price": "1000",
            },
        )

        self.assertEqual(response.status_code, 200)

        self.assertFalse(
            Receipt.objects.filter(
                store_name="数量ゼロスーパー",
                user=self.user_a,
            ).exists()
        )

    def test_user_cannot_create_receipt_with_negative_unit_price(self):
        self.client.login(username="user_a", password="password123")
        url = reverse("receipts:create")

        response = self.client.post(
            url + "?date=2026-11-23&category=food",
            {
                "store_name": "マイナス単価スーパー",
                "total_amount": 1000,
                "memo": "単価チェック",
                "items-TOTAL_FORMS": "1",
                "items-INITIAL_FORMS": "0",
                "items-MIN_NUM_FORMS": "0",
                "items-MAX_NUM_FORMS": "1000",
                "items-0-product_name": "テスト商品",
                "items-0-quantity": "1",
                "items-0-unit_price": "-1",
            },
        )

        self.assertEqual(response.status_code, 200)
        self.assertFalse(
            Receipt.objects.filter(
                store_name="マイナス単価スーパー",
                user=self.user_a,
            ).exists()
        )
