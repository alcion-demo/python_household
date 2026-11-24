# 家計簿アプリ

<img alt="Static Badge" src="https://img.shields.io/badge/wsl2-w?style=plastic&logo=linux&logoColor=000000&labelColor=%23FCC624&color=%23FCC624"> <img alt="Static Badge" src="https://img.shields.io/badge/ubuntu-u?style=plastic&logo=ubuntu&logoColor=%23ffffff&labelColor=%23E95420&color=%23E95420">
<img alt="Static Badge" src="https://img.shields.io/badge/Docker-d?style=plastic&logo=docker&logoColor=%23ffffff&labelColor=%232496ED&color=%232496ED">  
<img alt="Static Badge" src="https://img.shields.io/badge/NGINX-n?style=plastic&logo=nginx&logoColor=%23ffffff">
<img alt="Static Badge" src="https://img.shields.io/badge/alpine-l?style=plastic&logo=alpinelinux&logoColor=%23ffffff&labelColor=%230D597F&color=%230D597F">
<img alt="Static Badge" src="https://img.shields.io/badge/postgresql-%20p?style=plastic&logo=postgresql&logoColor=%23FFFFFF&labelColor=%234169E1&color=%234169E1">
<img alt="Static Badge" src="https://img.shields.io/badge/-pgadmin?style=plastic&logo=pgadmin&label=pgAdmin&labelColor=c1c1c1&color=c1c1c1">  
<img alt="Static Badge" src="https://img.shields.io/badge/-%20django?style=plastic&logo=django&logoColor=%23092E20&label=Django&labelColor=ffffff&color=ffffff">
<img alt="Static Badge" src="https://img.shields.io/badge/-%20gunicorn?style=plastic&logo=gunicorn&logoColor=%23499848&label=Gunicorn&labelColor=000000&color=000000">
<img alt="Static Badge" src="https://img.shields.io/badge/-Python?style=plastic&logo=Python&logoColor=%233776AB&label=Python&labelColor=000000&color=000000">  
<img alt="Static Badge" src="https://img.shields.io/badge/-%20plotly?style=plastic&logo=Plotly&logoColor=%237A76FF&label=Plotly&labelColor=000000&color=000000">
<img alt="Static Badge" src="https://img.shields.io/badge/-%20pandas?style=plastic&logo=pandas&logoColor=%23150458&label=pandas&labelColor=ffffff&color=ffffff">
<img alt="Static Badge" src="https://img.shields.io/badge/-openpyxl?style=plastic&logo=openpyxl&label=openpyxl&labelColor=c1c1c1&color=c1c1c1">  
<img alt="Static Badge" src="https://img.shields.io/badge/bootstrap-b?style=plastic&logo=bootstrap&logoColor=%23ffffff&labelColor=%237952B3&color=%237952B3">

## プロジェクト概要

DjangoとPostgreSQLを使用した、ログインユーザーごとの家計簿Webアプリケーションです。

- カレンダー上で購入日を選択し、レシートと商品明細を登録・編集・削除できます。
- 指定月のカテゴリ別支出、日別支出、過去6か月の支出推移をダッシュボードで確認できます。
- 指定月の支出明細をExcelファイルとして出力できます。
- レシートデータはログインユーザーごとに分離されます。
- 以前実装したLaravel+React版家計簿をDjangoへ移植。

## 学習・検証目的

- CRUDの基本的な設計・実装の理解
- DjangoにおけるMTVアーキテクチャの理解
- Django TemplatesとJavaScript・HTMXの連携
- 以前実装したLaravel+React版との構成・実装方法の比較検証
- 認証・認可とユーザー単位のデータ分離
- データベースとの連携および集計処理
- フレームワークごとの開発体験や設計思想の違いの確認

## 主な機能

- 認証フロー
  - ユーザー登録（Django標準の`UserCreationForm`）
  - ログイン・ログアウト
  - 登録後の自動ログイン
  - 認証が必要な画面へのアクセス制限
- dashboard
  - 指定月の食費＋日用品の月次集計・月内の日別推移をグラフ出力
  - 上記内容のExcel 出力
- 月間カレンダー表示
  - 日曜始まり・月曜始まりの切り替え
  - 前月・次月・今月表示
  - 日本の祝日名表示
  - 当該ユーザーのレシート登録日の表示
- レシート管理
  - 購入日とカテゴリを指定したレシート登録
  - 店舗名、レシート合計、メモの登録
  - 商品名、数量、単価、明細小計の登録
  - レシートと商品明細の編集・削除
  - 商品明細の追加
  - 日付別・カテゴリ別のレシート一覧
  - 明細が1件以上あることのフォーム検証
  - 他ユーザーのレシートを一覧・編集・削除できないユーザー分離

## 使用技術

| カテゴリ                           | 使用技術                                  |
| :--------------------------------- | :---------------------------------------- |
| **Backend**                        | Python 3.13, Django 5.2                   |
| **Frontend**                       | Django Templates, HTML, CSS, JavaScript   |
| **Web Server**                     | Nginx / Gunicorn                          |
| **Authentication / Authorization** | Django標準認証（django.contrib.auth）     |
| **Infrastructure**                 | Docker Compose (App / PostgreSQL / Nginx) |
| **OS Environment**                 | WSL2 (Ubuntu / Alpine Linux)              |
| **Database**                       | PostgreSQL 17                             |
| **Data Processing**                | pandas                                    |
| **Visualization**                  | Plotly                                    |
| **Excel Export**                   | openpyxl                                  |

## Laravel＋React版との比較

| 比較項目                           | Laravel＋React版              | Django版                                 |
| :--------------------------------- | :---------------------------- | :--------------------------------------- |
| **Backend**                        | Laravel                       | Django                                   |
| **Frontend**                       | React                         | Django Templates                         |
| **画面描画**                       | Reactによるコンポーネント描画 | Django Templatesによるサーバーサイド描画 |
| **画面の動的処理**                 | React Hooks                   | JavaScript / HTMX                        |
| **Authentication / Authorization** | Laravel fot                   | Django標準認証                           |
| **ORM **                           | Eloquent ORM                  | Django ORM                               |
| **Database**                       | MySQL                         | PostgreSQL                               |
| **Data Processing**                | Laravel側の実装               | pandas                                   |
| **Visualization**                  | Chart.js                      | Plotly                                   |
| **Excel Export**                   | PhpSpreadsheet(PhpOffice)     | openpyxl                                 |

## セットアップ手順

### 1. 環境変数ファイル作成後、インフラのビルド

```
docker compose up -d --build
```

### 2. Djangoプロジェクトを生成

```
docker compose exec app django-admin startproject config .
ls -la backend
```

### 3. compose.yamlを変更する

```
command: tail -f /dev/null
```

から

```
command: python manage.py runserver 0.0.0.0:8000
```

に変更

#### 4. requirements.txtに以下を追加

```
pandas
plotly
python-dotenv
jpholiday
openpyxl
```

パッケージインストールのためビルド

```
docker compose build app
```

### 5. Setting.pyを環境に合わせて変更

### 6. マイグレーション

```
docker compose exec app python manage.py migrate
```

### 7. bootstrapインストール

```
curl -L https://cdn.jsdelivr.net/npm/bootstrap@5.3.8/dist/css/bootstrap.min.css \
  -o backend/static/vendor/bootstrap/bootstrap.min.css
curl -L https://cdn.jsdelivr.net/npm/bootstrap@5.3.8/dist/js/bootstrap.bundle.min.js \
  -o backend/static/vendor/bootstrap/bootstrap.bundle.min.js
```

HTMXをダウンロード

```
curl -L https://unpkg.com/htmx.org@2.0.8/dist/htmx.min.js \
  -o backend/static/vendor/htmx/htmx.min.js
```

### 8. Nginxで静的ファイルを配信する設定

```
docker compose exec app python manage.py collectstatic --noinput
docker compose up -d --force-recreate nginx
```

#### 9. css確認

```
docker compose exec app python manage.py findstatic admin/css/base.css
docker compose exec app python manage.py findstatic vendor/bootstrap/bootstrap.min.css
```

#### 10. その他(コンパイル、構文チェック)

```
docker compose exec app python -m compileall 対象のパス
docker compose exec app python manage.py check
docker compose exec app python manage.py shell
```

#### 10. その他(変更の反映)

| カテゴリ                   | command                                                          |
| :------------------------- | :--------------------------------------------------------------- |
| **DjangoのPythonファイル** | 原則自動反映                                                     |
| **DjangoのHTML**           | 原則自動反映                                                     |
| **Nginx設定**              | docker compose up -d --force-recreate nginx                      |
| **Dockerfile**             | docker compose up -d --build app                                 |
| **requirements.txt**       | docker compose up -d --build app                                 |
| **Djangoの静的ファイル**   | docker compose exec app python manage.py collectstatic --noinput |

## ディレクトリ構成（主要部分）

- compose.yaml
- .env.example
- README.md
- G_README.md
- nginx/
  - default.conf
- pgadmin/
  - servers.json
  - pgpass
- data/
  - postgres/
- docker/
  - python/
    - Dockerfile
- backend/
  - manage.py
  - requirements.txt
  - db.sqlite3
  - config/
    - settings.py
    - urls.py
    - asgi.py
    - wsgi.py
  - templates/
    - base.html
  - static/
    - css/
      - analytics/
      - calendar_app/
      - receipts/
    - js/
      - analytics/
    - vendor/
      - bootstrap/
      - htmx/
  - staticfiles/
    - admin/
    - css/
    - js/
    - vendor/
  - apps/
    - accounts/
      - models.py
      - forms.py
      - urls.py
      - views/
        - login.py
        - signup.py
      - templates/
        - accounts/
    - analytics/
      - models.py
      - urls.py
      - views/
        - dashboard.py
        - excel_export.py
      - services/
        - dashboard_service.py
        - excel_export_service.py
      - templates/
        - analytics/
      - tests/
        - test_excel_export_service.py
        - test_excel_export_view.py
    - calendar_app/
      - models.py
      - urls.py
      - views/
        - calendar.py
      - services/
        - calendar_builder.py
      - templates/
        - calendar_app/
      - tests/
        - test_calendar_builder.py
    - receipts/
      - urls.py
      - forms/
        - receipt.py
      - models/
        - receipt.py
        - receipt_item.py
      - views/
        - create.py
        - add_item.py
        - list.py
        - edit.py
        - delete.py
        - empty_item.py
      - templates/
        - receipts/
      - tests/
        - test_delete.py
        - test_user_isolation.py
      - migrations/

## 設計・実装の特徴設計・実装の特徴

- バックエンドはDjangoの`apps`ディレクトリ配下に機能別モジュールを分割
- `accounts`はDjango標準認証を使用
- グラフ表示はテンプレートからダッシュボード用のJavaScriptを読み込み、JSON形式の集計データをPlotlyへ渡している
- フロントエンドは React Hooks でシンプルに API 連携し、CRUD 操作を実装
- Excel生成は`openpyxl`の`Workbook`で生成
- HTMXを明細行の動的追加に使用
- テストはDjango TestCaseでユーザー分離、削除、Excel出力などを確認

---

## 処理の流れ

```mermaid
graph TD
    U[ブラウザ] --> R[URLルーティング]
    R --> A[accounts 認証ビュー]
    R --> C[calendar_app カレンダービュー]
    R --> V[receipts レシートビュー]
    R --> D[analytics ダッシュボードビュー]

    C --> CB[build_month_calendar]
    C --> RM[(Receipt 検索)]

    V --> RF[ReceiptForm]
    V --> IF[ReceiptItem inline formset]
    RF --> RV[Receipt 保存]
    IF --> IV[ReceiptItem 保存]
    RV --> DB[(PostgreSQL)]
    IV --> DB

    D --> DS[dashboard_service]
    DS --> DB
    DS --> P[カテゴリ・日別・月別集計]
    P --> T[Dashboard HTML]
    P --> PL[Plotly グラフ]

    D --> E[export_excel]
    E --> ES[generate_expense_excel]
    ES --> DB
    ES --> X[openpyxl Workbook]
    X --> O[.xlsx レスポンス]

    A --> AU[Django 認証]
    AU --> DB
```

## クラス構成図

```mermaid
classDiagram
    class Receipt {
        +int id
        +User user
        +string store_name
        +date purchase_date
        +string category
        +int total_amount
        +string memo
        +datetime created_at
        +datetime updated_at
        +__str__()
    }

    class ReceiptItem {
        +int id
        +Receipt receipt
        +string product_name
        +int quantity
        +int unit_price
        +subtotal property
        +__str__()
    }

    class ReceiptForm {
        +ModelForm
        +store_name
        +total_amount
        +memo
    }

    class ReceiptItemFormSet {
        +inlineformset_factory
        +Receipt
        +ReceiptItem
        +clean()
    }

    class DashboardService {
        +get_dashboard_data(user, selected_month)
    }

    class ExcelExportService {
        +generate_expense_excel(user, selected_month)
    }

    class CalendarBuilder {
        +build_month_calendar(year, month, first_weekday)
    }

    class CustomLoginView {
        +LoginView
    }

    Receipt "1" *-- "many" ReceiptItem : items
    ReceiptForm ..> Receipt : 編集対象
    ReceiptItemFormSet ..> ReceiptItem : 登録・編集
    DashboardService ..> Receipt : 集計
    ExcelExportService ..> Receipt : 出力
    ExcelExportService ..> ReceiptItem : 明細出力
    CalendarBuilder ..> Receipt : 登録日の確認
```

## 今後の改善予定

- 他フレームワークへの移植検討
