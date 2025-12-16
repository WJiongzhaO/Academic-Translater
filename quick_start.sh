#!/bin/bash

echo "快速启动学术翻译系统（开发环境）..."
echo

# 检查Python是否安装
if ! command -v python3 &> /dev/null; then
    echo "错误: 未找到Python，请先安装Python"
    exit 1
fi

# 检查Node.js是否安装
if ! command -v node &> /dev/null; then
    echo "错误: 未找到Node.js，请先安装Node.js"
    exit 1
fi

# 安装Python依赖
echo "正在安装Python依赖..."
cd "$(dirname "$0")/services/coordinator" && pip install -r requirements.txt
cd "$(dirname "$0")/services/text_translation_service" && pip install -r requirements.txt
cd "$(dirname "$0")/services/image_translation_service" && pip install -r requirements.txt
cd "$(dirname "$0")/services/term_service" && pip install -r requirements.txt
cd "$(dirname "$0")/services/pdf_translation_service" && pip install -r requirements.txt

# 安装前端依赖
echo "正在安装前端依赖..."
cd "$(dirname "$0")/frontend" && npm install

# 启动所有服务
echo "正在启动所有服务..."
gnome-terminal -- bash -c "cd $(dirname "$0")/services/coordinator && python main.py; exec bash"
sleep 3
gnome-terminal -- bash -c "cd $(dirname "$0")/services/text_translation_service && python -m app.main; exec bash"
sleep 3
gnome-terminal -- bash -c "cd $(dirname "$0")/services/image_translation_service && python -m app.main; exec bash"
sleep 3
gnome-terminal -- bash -c "cd $(dirname "$0")/services/term_service && python -m app.main; exec bash"
sleep 3
gnome-terminal -- bash -c "cd $(dirname "$0")/services/pdf_translation_service && python -m app.main; exec bash"
sleep 3
gnome-terminal -- bash -c "cd $(dirname "$0")/frontend && npm run dev; exec bash"

echo
echo "系统启动完成！"
echo "前端地址: http://localhost:3000"
echo "API文档地址: http://localhost:8000/docs"
echo