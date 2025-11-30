from flask import Blueprint, render_template, request, jsonify, redirect, url_for
from datetime import datetime
from sqlalchemy import func, extract
from app import db
from app.models import Expense, Income

bp = Blueprint('main', __name__)

# 預設分類
CATEGORIES = ['食費', '交通', '購物', '娛樂', '醫療', '其他']

# 預設收入來源
INCOME_SOURCES = ['薪資', '投資', '兼職', '獎金', '禮金', '其他']

@bp.route('/')
def index():
    """主頁面 - 顯示所有支出和收入"""
    expenses = Expense.query.order_by(Expense.date.desc()).all()
    
    # 計算每月總額
    monthly_totals = db.session.query(
        extract('year', Expense.date).label('year'),
        extract('month', Expense.date).label('month'),
        func.sum(Expense.amount).label('total')
    ).group_by(
        extract('year', Expense.date),
        extract('month', Expense.date)
    ).order_by(
        extract('year', Expense.date).desc(),
        extract('month', Expense.date).desc()
    ).all()
    
    return render_template('index.html', 
                         expenses=expenses, 
                         categories=CATEGORIES,
                         income_sources=INCOME_SOURCES,
                         monthly_totals=monthly_totals)

@bp.route('/transactions')
def transactions():
    """交易明細頁面"""
    return render_template('transactions.html')

@bp.route('/api/expenses', methods=['GET'])
def get_expenses():
    """API - 獲取所有支出"""
    expenses = Expense.query.order_by(Expense.date.desc()).all()
    return jsonify([expense.to_dict() for expense in expenses])

@bp.route('/api/expenses', methods=['POST'])
def add_expense():
    """API - 新增支出"""
    data = request.get_json()
    
    try:
        expense = Expense(
            date=datetime.strptime(data['date'], '%Y-%m-%d').date(),
            category=data['category'],
            amount=float(data['amount']),
            note=data.get('note', '')
        )
        db.session.add(expense)
        db.session.commit()
        
        return jsonify({
            'success': True,
            'message': '支出已新增',
            'expense': expense.to_dict()
        }), 201
    except Exception as e:
        db.session.rollback()
        return jsonify({
            'success': False,
            'message': f'錯誤: {str(e)}'
        }), 400

@bp.route('/api/expenses/<int:expense_id>', methods=['GET'])
def get_expense(expense_id):
    """API - 獲取單筆支出"""
    expense = Expense.query.get_or_404(expense_id)
    return jsonify(expense.to_dict())

@bp.route('/api/expenses/<int:expense_id>', methods=['PUT'])
def update_expense(expense_id):
    """API - 編輯支出"""
    expense = Expense.query.get_or_404(expense_id)
    data = request.get_json()
    
    try:
        if 'date' in data:
            expense.date = datetime.strptime(data['date'], '%Y-%m-%d').date()
        if 'category' in data:
            expense.category = data['category']
        if 'amount' in data:
            expense.amount = float(data['amount'])
        if 'note' in data:
            expense.note = data['note']
        
        db.session.commit()
        
        return jsonify({
            'success': True,
            'message': '支出已更新',
            'expense': expense.to_dict()
        })
    except Exception as e:
        db.session.rollback()
        return jsonify({
            'success': False,
            'message': f'錯誤: {str(e)}'
        }), 400

@bp.route('/api/expenses/<int:expense_id>', methods=['DELETE'])
def delete_expense(expense_id):
    """API - 刪除支出"""
    expense = Expense.query.get_or_404(expense_id)
    
    try:
        db.session.delete(expense)
        db.session.commit()
        
        return jsonify({
            'success': True,
            'message': '支出已刪除'
        })
    except Exception as e:
        db.session.rollback()
        return jsonify({
            'success': False,
            'message': f'錯誤: {str(e)}'
        }), 400

@bp.route('/edit/<int:expense_id>')
def edit(expense_id):
    """編輯頁面"""
    expense = Expense.query.get_or_404(expense_id)
    return render_template('edit.html', 
                         expense=expense, 
                         categories=CATEGORIES)

@bp.route('/api/monthly-total')
def get_monthly_total():
    """API - 獲取每月總額"""
    monthly_totals = db.session.query(
        extract('year', Expense.date).label('year'),
        extract('month', Expense.date).label('month'),
        func.sum(Expense.amount).label('total')
    ).group_by(
        extract('year', Expense.date),
        extract('month', Expense.date)
    ).order_by(
        extract('year', Expense.date).desc(),
        extract('month', Expense.date).desc()
    ).all()
    
    return jsonify([{
        'year': int(item.year),
        'month': int(item.month),
        'total': float(item.total)
    } for item in monthly_totals])

# ============ 收入管理 API ============

@bp.route('/api/incomes', methods=['GET'])
def get_incomes():
    """API - 獲取所有收入"""
    incomes = Income.query.order_by(Income.date.desc()).all()
    return jsonify([income.to_dict() for income in incomes])

@bp.route('/api/incomes', methods=['POST'])
def add_income():
    """API - 新增收入"""
    data = request.get_json()
    
    try:
        income = Income(
            date=datetime.strptime(data['date'], '%Y-%m-%d').date(),
            source=data['source'],
            amount=float(data['amount']),
            note=data.get('note', '')
        )
        db.session.add(income)
        db.session.commit()
        
        return jsonify({
            'success': True,
            'message': '收入已新增',
            'income': income.to_dict()
        }), 201
    except Exception as e:
        db.session.rollback()
        return jsonify({
            'success': False,
            'message': f'錯誤: {str(e)}'
        }), 400

@bp.route('/api/incomes/<int:income_id>', methods=['GET'])
def get_income(income_id):
    """API - 獲取單筆收入"""
    income = Income.query.get_or_404(income_id)
    return jsonify(income.to_dict())

@bp.route('/api/incomes/<int:income_id>', methods=['PUT'])
def update_income(income_id):
    """API - 編輯收入"""
    income = Income.query.get_or_404(income_id)
    data = request.get_json()
    
    try:
        if 'date' in data:
            income.date = datetime.strptime(data['date'], '%Y-%m-%d').date()
        if 'source' in data:
            income.source = data['source']
        if 'amount' in data:
            income.amount = float(data['amount'])
        if 'note' in data:
            income.note = data['note']
        
        db.session.commit()
        
        return jsonify({
            'success': True,
            'message': '收入已更新',
            'income': income.to_dict()
        })
    except Exception as e:
        db.session.rollback()
        return jsonify({
            'success': False,
            'message': f'錯誤: {str(e)}'
        }), 400

@bp.route('/api/incomes/<int:income_id>', methods=['DELETE'])
def delete_income(income_id):
    """API - 刪除收入"""
    income = Income.query.get_or_404(income_id)
    
    try:
        db.session.delete(income)
        db.session.commit()
        
        return jsonify({
            'success': True,
            'message': '收入已刪除'
        })
    except Exception as e:
        db.session.rollback()
        return jsonify({
            'success': False,
            'message': f'錯誤: {str(e)}'
        }), 400

@bp.route('/api/balance')
def get_balance():
    """API - 獲取總收支和餘額"""
    # 計算總支出
    total_expense = db.session.query(func.sum(Expense.amount)).scalar() or 0
    
    # 計算總收入
    total_income = db.session.query(func.sum(Income.amount)).scalar() or 0
    
    # 計算餘額
    balance = total_income - total_expense
    
    return jsonify({
        'total_income': float(total_income),
        'total_expense': float(total_expense),
        'balance': float(balance)
    })

@bp.route('/api/monthly-balance')
def get_monthly_balance():
    """API - 獲取每月收支和餘額"""
    # 獲取每月支出
    expense_monthly = db.session.query(
        extract('year', Expense.date).label('year'),
        extract('month', Expense.date).label('month'),
        func.sum(Expense.amount).label('total')
    ).group_by(
        extract('year', Expense.date),
        extract('month', Expense.date)
    ).all()
    
    # 獲取每月收入
    income_monthly = db.session.query(
        extract('year', Income.date).label('year'),
        extract('month', Income.date).label('month'),
        func.sum(Income.amount).label('total')
    ).group_by(
        extract('year', Income.date),
        extract('month', Income.date)
    ).all()
    
    # 整合數據
    monthly_data = {}
    
    for item in expense_monthly:
        key = f"{int(item.year)}-{int(item.month):02d}"
        if key not in monthly_data:
            monthly_data[key] = {'expense': 0, 'income': 0}
        monthly_data[key]['expense'] = float(item.total)
    
    for item in income_monthly:
        key = f"{int(item.year)}-{int(item.month):02d}"
        if key not in monthly_data:
            monthly_data[key] = {'expense': 0, 'income': 0}
        monthly_data[key]['income'] = float(item.total)
    
    # 計算餘額
    result = []
    for month in sorted(monthly_data.keys(), reverse=True):
        data = monthly_data[month]
        result.append({
            'month': month,
            'income': data['income'],
            'expense': data['expense'],
            'balance': data['income'] - data['expense']
        })
    
    return jsonify(result)
