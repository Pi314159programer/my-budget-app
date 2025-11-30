from datetime import datetime
from app import db

class Expense(db.Model):
    """支出記錄模型"""
    __tablename__ = 'expenses'
    
    id = db.Column(db.Integer, primary_key=True)
    date = db.Column(db.Date, nullable=False, default=datetime.today)
    category = db.Column(db.String(50), nullable=False)
    amount = db.Column(db.Float, nullable=False)
    note = db.Column(db.String(200), default='')
    created_at = db.Column(db.DateTime, nullable=False, default=datetime.now)
    updated_at = db.Column(db.DateTime, nullable=False, default=datetime.now, onupdate=datetime.now)
    
    def to_dict(self):
        """轉換為字典"""
        return {
            'id': self.id,
            'date': self.date.isoformat(),
            'category': self.category,
            'amount': self.amount,
            'note': self.note,
            'type': 'expense'
        }
    
    def __repr__(self):
        return f'<Expense {self.date} {self.category} {self.amount}>'


class Income(db.Model):
    """收入記錄模型"""
    __tablename__ = 'incomes'
    
    id = db.Column(db.Integer, primary_key=True)
    date = db.Column(db.Date, nullable=False, default=datetime.today)
    source = db.Column(db.String(50), nullable=False)
    amount = db.Column(db.Float, nullable=False)
    note = db.Column(db.String(200), default='')
    created_at = db.Column(db.DateTime, nullable=False, default=datetime.now)
    updated_at = db.Column(db.DateTime, nullable=False, default=datetime.now, onupdate=datetime.now)
    
    def to_dict(self):
        """轉換為字典"""
        return {
            'id': self.id,
            'date': self.date.isoformat(),
            'source': self.source,
            'amount': self.amount,
            'note': self.note,
            'type': 'income'
        }
    
    def __repr__(self):
        return f'<Income {self.date} {self.source} {self.amount}>'
