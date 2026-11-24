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

- Django標準認証を使用した認証基盤
- Djangoアプリケーション
- Docker Compose による開発環境の定義
- 以前実装したLaravel+React版家計簿をDjangoへ移植。

## 学習・検証目的

- CRUD の理解
- 以前実装したLaravel+React版
- バックエンドを中心とした開発において、フロントエンドとの連携に必要な知識・実装の理解
- 一連の流れの検証
- 他フレームワークとの構成の差分検証

## 主な機能

- 認証フロー
  - ユーザー認証（Django標準認証）
- フロントエンド骨格（Django Templates）
- dashboard
  - 指定月の食費＋日用品の月次集計・月内の日別推移をグラフ出力
  - 上記内容のExcel 出力
- レシート管理
  - カレンダー描画、日付を選択し、レシートを登録
  - レシート・商品明細の一覧表示、登録、編集、削除 (CRUD)を実装
  - 購入日、店舗名、カテゴリ、商品名、数量、単価、合計金額の管理

## 使用技術

| カテゴリ                           | 使用技術                                  |
| :--------------------------------- | :---------------------------------------- |
| **Backend**                        | Python 3.13, Django 5.2                   |
| **Frontend**                       | Django Templates, HTML, CSS, JavaScript   |
| **AI**                             | Laravel AI / Gemini（AI SDK）             |
| **Authentication / Authorization** | Django標準認証（django.contrib.auth）     |
| **Infrastructure**                 | Docker Compose (App / PostgreSQL / Nginx) |
| **OS Environment**                 | WSL2 (Ubuntu / Alpine Linux)              |
| **Database**                       | PostgreSQL 17                             |
| **Data Processing**                | pandas                                    |
| **Visualization**                  | Plotly                                    |
| **Excel Export**                   | openpyxl                                  |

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

## ディレクトリ構成（主要部分）後で書き直す

- compose.yaml
- php
  - `Dockerfile`
- nginx
  - `default.conf`
- backend
  - `artisan`
  - composer.json
  - package.json
  - .env.example
  - `routes/`
    - web.php
    - api.php
  - `app/`
    - `Http/`
      - `Controllers/`
        - Controller.php
        - `Shopping/`
          - ShoppingController.php
          - RecipeController.php
        - `User/`
          - UserController.php
        - `Admin/`
          - AdminUserController.php
      - `Middleware/`
        - Admin.php
      - `Requests/`
        - StoreShoppingRequest.php
        - UpdateShoppingRequest.php
        - SuggestionRequest.php
        - UpdateProfileRequest.php
        - UpdatePasswordRequest.php
    - `Models/`
      - User.php
      - ShoppingItem.php
      - CurrentCart.php
      - PurchaseLog.php
    - `Services/`
      - ShoppingService.php
      - RecipeGenerator.php
      - RecipeShareService.php
      - UserService.php
    - `Jobs/`
      - GenerateRecipeJob.php
    - `Ai/`
      - `Agents/`
        - NoblemanAgent.php
    - `Providers/`
      - AppServiceProvider.php
      - FortifyServiceProvider.php
    - `Actions/`
      - `Fortify/`
        - CreateNewUser.php
        - UpdateUserPassword.php
        - ResetUserPassword.php
        - UpdateUserProfileInformation.php
        - PasswordValidationRules.php
    - `Enums/`
      - ShopType.php
  - `resources/`
    - `views/`
      - welcome.blade.php
  - `database/`
    - `migrations/`
- frontend
  - package.json
  - README.md
  - `src/`
    - `components/`
      - `Layout/`
        - AppLayout.tsx
      - `Header.tsx`
      - `BottomNav.tsx`
      - `ApplicationLogo.tsx`
    - `pages/`
      - `shopping/`
        - ShoppingPage.tsx
        - ListSection.tsx
        - EditForm.tsx
        - HistorySection.tsx
        - `recipe/`
          - RecipeSection.tsx
          - RecipeCard.tsx
          - RecipeSharePage.tsx
      - `Admin/`
        - `User/`
          - UserForm.tsx
          - UserItem.tsx
          - UserEditForm.tsx
        - AdminUserPage.tsx
      - `Settings/`
        - SettingsPage.tsx
    - `utils/`
      - axios.ts
    - App.tsx
    - `main.tsx`
    - `login.tsx`
    - `Register.tsx`
  - `public/`

## 設計・実装の特徴設計・実装の特徴　後で書き直す

- バックエンドはサービス層とモデル層に分離
  - ShoppingService
  - UserService
  - RecipeGenerator
  - RecipeShareService
- モデルでスコープとキャストを定義
- AI 献立生成はジョブ化
- フロントエンドは状態管理を React の useState / useEffect で実施
- フロントエンドは React Hooks でシンプルに API 連携し、CRUD 操作を実装

---

## 処理の流れ　後で書き直す

```mermaid
graph TD
    A[React Frontend] -->|ログイン/登録/API呼び出し| B[Axios]
    B --> C[Laravel API Routes]
    C --> D[ShoppingController]
    C --> E[AdminUserController]
    C --> F[UserController]
    C --> G[RecipeController]

    D --> H[ShoppingService]
    H --> I[CurrentCart]
    H --> J[PurchaseLog]
    H --> K[ShoppingItem]

    E --> L[UserService]
    L --> M[User]

    G --> N[GenerateRecipeJob]
    N --> O[RecipeGenerator]
    O --> P[NoblemanAgent]
    P --> Q[AI Provider]
    N --> R[Cache]

    C --> S[Fortify + Sanctum]
    S --> T[User Auth]

    I --> U[(MySQL / SQLite depending on env)]
    J --> U
    M --> U
```

## クラス構成図　後で書き直す

```mermaid
classDiagram
    class User {
        +id
        +name
        +email
        +password
        +is_admin
        +casts()
    }

    class ShoppingItem {
        +id
        +user_id
        +name
        +is_active
        +recentPurchaseLogs()
        +scopeActive()
        +scopeForUser()
    }

    class CurrentCart {
        +id
        +shopping_item_id
        +price
        +quantity
        +shop_type
        +item()
        +scopeForUser()
    }

    class PurchaseLog {
        +id
        +shopping_item_id
        +price
        +quantity
        +shop_type
        +purchased_at
        +item()
        +scopeForUser()
        +getPurchasedDateStringAttribute()
        +getFrequentItems()
        +getRecentPurchaseIn3Days()
    }

    class ShoppingController {
        +index()
        +store()
        +update()
        +destroy()
        +purchase()
    }

    class AdminUserController {
        +index()
        +store()
        +update()
        +destroy()
    }

    class UserController {
        +update()
        +destroy()
        +updatePassword()
    }

    class RecipeController {
        +store()
        +show()
        +shared()
    }

    class ShoppingService {
        +savePurchase()
        +recordPurchase()
        +deleteCart()
        +isInvalid()
        +getRecentPurchasedAt()
        +updateCart()
    }

    class UserService {
        +createUser()
        +userList()
    }

    class RecipeGenerator {
        +generate()
    }

    class NoblemanAgent {
        +instructions()
        +messages()
        +tools()
        +schema()
    }

    class GenerateRecipeJob {
        +handle()
    }

    class RecipeShareService {
        +encode()
        +decode()
    }

    User --> ShoppingItem
    ShoppingItem --> CurrentCart
    ShoppingItem --> PurchaseLog
    ShoppingController --> ShoppingService
    AdminUserController --> UserService
    RecipeController --> ShoppingService
    RecipeController --> RecipeShareService
    GenerateRecipeJob --> RecipeGenerator
    RecipeGenerator --> NoblemanAgent
```

## 今後の改善予定　後で書き直す

- キュー処理の改善検討
