"""WSGI 入口點用於生產環境"""
import os
from dotenv import load_dotenv
from app import create_app, db

# 載入環境變數
load_dotenv()

# 建立應用
app = create_app()

# 生產環境初始化
with app.app_context():
    db.create_all()

if __name__ == "__main__":
    app.run()
