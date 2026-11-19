FROM python:3.13-slim

# Python設定
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

WORKDIR /var/www/html

# PostgreSQL接続に必要なライブラリ
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    libpq-dev \
    && rm -rf /var/lib/apt/lists/*

# Pythonライブラリ
COPY requirements.txt /tmp/requirements.txt

RUN pip install --no-cache-dir --upgrade pip \
    && pip install --no-cache-dir -r /tmp/requirements.txt

# ホスト側のmiuと同じUID/GIDでユーザーを作成
ARG UID=1000
ARG GID=1000

RUN groupadd --gid ${GID} appgroup \
    && useradd --uid ${UID} --gid ${GID} \
       --create-home --shell /bin/bash appuser \
    && chown -R appuser:appgroup /var/www/html

# rootではなくappuserで実行
USER appuser

EXPOSE 8000
