#!/bin/bash

# 記帳本 - macOS/Linux 啟動指令碼

# 設定色彩
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
NC='\033[0m' # No Color

# 檢查 Python 是否已安裝
if ! command -v python3 &> /dev/null; then
    echo -e "${RED}錯誤: 未安裝 Python${NC}"
    echo "請從 https://www.python.org 下載並安裝 Python 3.8+"
    exit 1
fi

# 檢查虛擬環境是否存在，如果不存在則建立
if [ ! -d "venv" ]; then
    echo "正在建立虛擬環境..."
    python3 -m venv venv
fi

# 啟動虛擬環境
source venv/bin/activate

# 安裝相依套件
echo "正在檢查相依套件..."
pip install -q -r requirements.txt

# 啟動應用
echo ""
echo "============================================"
echo -e "${GREEN}記帳本應用已啟動！${NC}"
echo "============================================"
echo ""
echo "請在瀏覽器中訪問: http://127.0.0.1:5000"
echo ""
echo -e "${YELLOW}按 Ctrl+C 停止應用${NC}"
echo ""

python run.py
