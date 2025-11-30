@echo off
REM 記帳本 - Windows 啟動指令碼

REM 檢查 Python 是否已安裝
python --version >nul 2>&1
if errorlevel 1 (
    echo 錯誤: 未安裝 Python
    echo 請從 https://www.python.org 下載並安裝 Python 3.8+
    pause
    exit /b 1
)

REM 檢查虛擬環境是否存在，如果不存在則建立
if not exist venv (
    echo 正在建立虛擬環境...
    python -m venv venv
)

REM 啟動虛擬環境
call venv\Scripts\activate.bat

REM 安裝相依套件
echo 正在檢查相依套件...
pip install -q -r requirements.txt

REM 啟動應用
echo.
echo ============================================
echo 記帳本應用已啟動！
echo ============================================
echo.
echo 請在瀏覽器中訪問: http://127.0.0.1:5000
echo.
echo 按 Ctrl+C 停止應用
echo.

python run.py

pause
