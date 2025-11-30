FROM python:3.11-slim

WORKDIR /app

# 安裝系統依賴
RUN apt-get update && apt-get install -y \
    gcc \
    && rm -rf /var/lib/apt/lists/*

# 複製需求檔案並安裝 Python 依賴
COPY requirements-prod.txt .
RUN pip install --no-cache-dir -r requirements-prod.txt

# 複製應用程式
COPY . .

# 建立資料庫目錄
RUN mkdir -p instance

# 公開埠
EXPOSE 5000

# 設置環境變數
ENV FLASK_APP=run.py
ENV FLASK_ENV=production

# 初始化資料庫並運行應用
CMD ["gunicorn", "--workers", "4", "--bind", "0.0.0.0:5000", "wsgi:app"]
