from flask import Flask
from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

def create_app(config_name='config.Config'):
    """應用工廠函數"""
    app = Flask(__name__)
    app.config.from_object(config_name)
    
    # 初始化資料庫
    db.init_app(app)
    
    with app.app_context():
        # 導入模型
        from app.models import Expense, Income
        
        # 建立資料表
        db.create_all()
    
    # 註冊藍圖
    from app.routes import bp
    app.register_blueprint(bp)
    
    return app
