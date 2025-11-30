# 記帳本應用 - Budget App

一個簡單但功能完整的Python Flask記帳軟體。

## 功能特性

- ✅ **新增支出**：輸入日期、分類、金額、備註
- ✅ **查看支出**：以時間倒序顯示所有支出
- ✅ **編輯支出**：修改已記錄的支出
- ✅ **刪除支出**：移除不需要的支出記錄
- ✅ **月份統計**：自動計算每月總額
- ✅ **分類管理**：預設分類（食費、交通、購物、娛樂、醫療、其他）
- ✅ **本地存儲**：使用SQLite資料庫

## 技術棧

- **後端**：Python Flask + Flask-SQLAlchemy
- **前端**：HTML5 + CSS3 + JavaScript
- **資料庫**：SQLite
- **API**：RESTful API

## 專案結構

```
budgetapp/
├── app/                      # Flask應用程式
│   ├── __init__.py          # 應用初始化
│   ├── models.py            # 資料模型
│   ├── routes.py            # 路由和業務邏輯
│   ├── templates/           # HTML模板
│   │   ├── base.html        # 基礎模板
│   │   ├── index.html       # 首頁
│   │   └── edit.html        # 編輯頁面
│   └── static/              # 靜態檔案
│       ├── style.css        # 樣式表
│       └── script.js        # JavaScript指令碼
├── instance/                # 執行時資料
│   └── budget.db           # SQLite資料庫
├── run.py                   # 主程式入口
├── config.py               # 應用配置
├── requirements.txt        # 相依套件
└── README.md              # 此檔案
```

## 安裝和執行

### 1. 安裝相依套件

```bash
pip install -r requirements.txt
```

### 2. 執行應用

```bash
python run.py
```

應用將在 `http://127.0.0.1:5000` 執行

## 使用說明

### 新增支出

1. 填入表單中的日期、分類、金額、備註
2. 點擊「新增支出」按鈕
3. 支出記錄會立即顯示在列表中

### 查看支出

- 主頁面會顯示所有支出記錄
- 按時間倒序排列（最新的在上）

### 編輯支出

1. 點擊支出列表中的「編輯」按鈕
2. 修改所需資訊
3. 點擊「保存更改」

### 刪除支出

1. 點擊支出列表中的「刪除」按鈕
2. 確認刪除提示
3. 支出記錄將被移除

### 月份統計

月份統計會自動計算每月的總支出，顯示在首頁的統計區域

## API端點

### 獲取所有支出
```
GET /api/expenses
```

### 新增支出
```
POST /api/expenses
Content-Type: application/json

{
    "date": "2024-01-15",
    "category": "食費",
    "amount": 150.50,
    "note": "午餐"
}
```

### 獲取單筆支出
```
GET /api/expenses/<id>
```

### 編輯支出
```
PUT /api/expenses/<id>
Content-Type: application/json

{
    "date": "2024-01-15",
    "category": "食費",
    "amount": 150.50,
    "note": "午餐"
}
```

### 刪除支出
```
DELETE /api/expenses/<id>
```

### 獲取月份統計
```
GET /api/monthly-total
```

## 分類列表

- 食費
- 交通
- 購物
- 娛樂
- 醫療
- 其他

## 資料模型

### Expense（支出）

| 欄位 | 類型 | 說明 |
|------|------|------|
| id | Integer | 主鍵 |
| date | Date | 支出日期 |
| category | String(50) | 支出分類 |
| amount | Float | 支出金額 |
| note | String(200) | 備註 |
| created_at | DateTime | 建立時間 |
| updated_at | DateTime | 最後更新時間 |

## 開發筆記

- 使用Flask-SQLAlchemy進行資料庫操作
- 前端使用原生JavaScript (無依賴)
- CSS使用Grid和Flexbox進行響應式設計
- 支援行動裝置

## 未來改進

- [ ] 用戶認證和多用戶支援
- [ ] 資料匯出功能 (CSV/PDF)
- [ ] 圖表統計（圖形化顯示）
- [ ] 分類自訂功能
- [ ] 預算警告功能
- [ ] 資料備份還原

## 授權

此專案為個人學習項目，可自由使用和修改。
"# my-budget-app" 
"# my-budget-app2" 
