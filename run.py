import os
from app import create_app

# 建立應用
app = create_app()

if __name__ == '__main__':
    # 開發環境設定
    os.environ['FLASK_ENV'] = 'development'
    os.environ['FLASK_DEBUG'] = '1'
    
    # 啟動Flask開發伺服器
    app.run(debug=True, host='127.0.0.1', port=5000)
