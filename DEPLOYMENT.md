# 記帳本 - 部署指南

本指南提供多種方式部署記帳本應用程式。

## 目錄

1. [本地運行](#本地運行)
2. [Heroku 部署（推薦）](#heroku-部署)
3. [PythonAnywhere 部署](#pythonanywhere-部署)
4. [Docker 容器化部署](#docker-容器化部署)
5. [自建服務器部署](#自建服務器部署)
6. [Windows 應用程式打包](#windows-應用程式打包)

---

## 本地運行

### 前置條件
- Python 3.8+
- pip 包管理器

### 安裝步驟

1. **克隆或下載專案**
```bash
cd budgetapp
```

2. **安裝相依套件**
```bash
pip install -r requirements.txt
```

3. **運行應用**
```bash
python run.py
```

4. **訪問應用**
打開瀏覽器訪問：`http://127.0.0.1:5000`

---

## Heroku 部署

Heroku 是最簡單的部署方式，免費層級可用。

### 前置條件
- Heroku 帳戶（https://www.heroku.com）
- Heroku CLI（https://devcenter.heroku.com/articles/heroku-cli）
- Git

### 部署步驟

1. **登入 Heroku**
```bash
heroku login
```

2. **建立 Heroku 應用**
```bash
heroku create your-app-name
```

3. **部署應用**
```bash
git push heroku main
```

4. **初始化資料庫**
```bash
heroku run python -c "from app import create_app; create_app()"
```

5. **訪問應用**
```bash
heroku open
```

### Heroku 配置文件

已包含以下文件用於 Heroku 部署：
- `Procfile` - 告訴 Heroku 如何運行應用
- `runtime.txt` - 指定 Python 版本

---

## PythonAnywhere 部署

PythonAnywhere 提供免費 Python 虛擬主機。

### 部署步驟

1. **註冊 PythonAnywhere 帳戶**
訪問 https://www.pythonanywhere.com

2. **上傳專案檔案**
- 使用 Web 介面上傳或使用 Git 克隆

3. **設置虛擬環境**
```bash
mkvirtualenv --python=/usr/bin/python3.9 budgetapp
pip install -r requirements.txt
```

4. **配置 Web 應用**
- 在 Web 標籤中新增 Flask 應用
- 配置 WSGI 檔案指向 `wsgi.py`

5. **重新載入應用**
點擊 Web 標籤中的「Reload」按鈕

---

## Docker 容器化部署

使用 Docker 確保應用在任何環境中一致運行。

### 前置條件
- Docker（https://www.docker.com）

### 部署步驟

1. **構建 Docker 鏡像**
```bash
docker build -t budgetapp .
```

2. **運行 Docker 容器**
```bash
docker run -p 5000:5000 -v budgetapp_data:/app/instance budgetapp
```

3. **訪問應用**
打開瀏覽器訪問：`http://localhost:5000`

### Docker 環境變數

在運行容器時設置環境變數：
```bash
docker run -p 5000:5000 \
  -e FLASK_ENV=production \
  -e SECRET_KEY=your-secret-key \
  -v budgetapp_data:/app/instance \
  budgetapp
```

---

## 自建服務器部署

### 前置條件
- Linux 服務器（Ubuntu 20.04+ 推薦）
- root 或 sudo 存取權限

### 部署步驟

1. **更新系統**
```bash
sudo apt update && sudo apt upgrade -y
```

2. **安裝 Python 和依賴項**
```bash
sudo apt install python3 python3-pip python3-venv nginx supervisor -y
```

3. **克隆專案**
```bash
cd /var/www
sudo git clone https://github.com/yourusername/budgetapp.git
sudo chown -R www-data:www-data budgetapp
```

4. **建立虛擬環境**
```bash
cd budgetapp
python3 -m venv venv
source venv/bin/activate
pip install -r requirements-prod.txt
```

5. **配置 Gunicorn**
編輯 `/etc/supervisor/conf.d/budgetapp.conf`：

```ini
[program:budgetapp]
directory=/var/www/budgetapp
command=/var/www/budgetapp/venv/bin/gunicorn --workers 4 --bind 0.0.0.0:8000 wsgi:app
user=www-data
autostart=true
autorestart=true
redirect_stderr=true
stdout_logfile=/var/log/budgetapp.log
```

6. **配置 Nginx**
編輯 `/etc/nginx/sites-available/budgetapp`：

```nginx
server {
    listen 80;
    server_name your-domain.com;

    location / {
        proxy_pass http://127.0.0.1:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }

    location /static/ {
        alias /var/www/budgetapp/app/static/;
    }
}
```

7. **啟用站點**
```bash
sudo ln -s /etc/nginx/sites-available/budgetapp /etc/nginx/sites-enabled/
sudo nginx -t
sudo systemctl restart nginx supervisor
```

8. **配置 SSL 證書（可選）**
使用 Let's Encrypt：
```bash
sudo apt install certbot python3-certbot-nginx -y
sudo certbot --nginx -d your-domain.com
```

---

## Windows 應用程式打包

將 Flask 應用打包為獨立的 Windows 應用程式。

### 使用 PyInstaller

1. **安裝 PyInstaller**
```bash
pip install pyinstaller
```

2. **建立 Windows 可執行檔**
```bash
pyinstaller --onefile --windowed --icon=app.ico run.py
```

3. **可執行檔位置**
生成的 `.exe` 檔案位於 `dist/` 目錄

### 使用 Nuitka（更快的性能）

1. **安裝 Nuitka**
```bash
pip install nuitka
```

2. **編譯**
```bash
python -m nuitka --onefile run.py
```

---

## 環境變數配置

在 `.env` 檔案中設置敏感配置：

```env
FLASK_ENV=production
SECRET_KEY=your-super-secret-key
DATABASE_URL=sqlite:///budgetapp.db
```

在應用中加載環境變數：

```python
from dotenv import load_dotenv
import os

load_dotenv()
SECRET_KEY = os.getenv('SECRET_KEY', 'default-dev-key')
```

---

## 性能最佳實踐

### 1. 使用 Gunicorn 而非開發伺服器
```bash
gunicorn --workers 4 --bind 0.0.0.0:8000 wsgi:app
```

### 2. 啟用 GZIP 壓縮（Nginx）
```nginx
gzip on;
gzip_types text/plain text/css application/json application/javascript;
```

### 3. 使用 Redis 緩存（可選）
```python
from flask_caching import Cache

cache = Cache(app, config={'CACHE_TYPE': 'redis'})
```

### 4. 數據庫最佳化
- 定期備份 SQLite 資料庫
- 考慮遷移至 PostgreSQL 生產環境

---

## 故障排除

### 1. 無法連接資料庫
```bash
# 初始化資料庫
python -c "from app import create_app; create_app()"
```

### 2. 靜態檔案未載入
```bash
# 確保 Nginx/Apache 正確配置靜態路徑
# 或在 Flask 中收集靜態檔案
flask collect-static
```

### 3. 記憶體不足
減少 Gunicorn workers 數量：
```bash
gunicorn --workers 2 wsgi:app
```

---

## 監控和維護

### 1. 應用日誌
```bash
# 查看應用日誌
tail -f /var/log/budgetapp.log
```

### 2. 定期備份
```bash
# 備份資料庫
cp instance/budget.db instance/budget.db.backup
```

### 3. 自動重啟
使用 systemd 或 supervisor 確保應用崩潰時自動重啟

---

## 安全建議

1. ✅ **更改 SECRET_KEY**
   - 使用強隨機密鑰：`python -c "import secrets; print(secrets.token_hex(32))"`

2. ✅ **啟用 HTTPS**
   - 使用 Let's Encrypt 或其他 SSL 提供者

3. ✅ **定期更新依賴項**
   ```bash
   pip install -U -r requirements.txt
   ```

4. ✅ **設置防火牆**
   - 只開放必要的端口（80, 443）

5. ✅ **定期備份**
   - 設置自動備份腳本

---

## 獲取幫助

如遇到問題，請檢查：
- Flask 官方文檔：https://flask.palletsprojects.com
- Heroku 文檔：https://devcenter.heroku.com
- SQLAlchemy 文檔：https://docs.sqlalchemy.org

---

**祝部署順利！** 🚀
