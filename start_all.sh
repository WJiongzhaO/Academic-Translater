#!/bin/bash

echo "启动学术翻译系统..."
echo

echo "1. 启动协调器服务 (端口: 8000)"
gnome-terminal -- bash -c "cd $(dirname "$0")/services/coordinator && python main.py; exec bash"

echo "2. 启动文本翻译服务 (端口: 8001)"
gnome-terminal -- bash -c "cd $(dirname "$0")/services/text_translation_service && python -m app.main; exec bash"

echo "3. 启动图片翻译服务 (端口: 8002)"
gnome-terminal -- bash -c "cd $(dirname "$0")/services/image_translation_service && python -m app.main; exec bash"

echo "4. 启动术语服务 (端口: 8003)"
gnome-terminal -- bash -c "cd $(dirname "$0")/services/term_service && python -m app.main; exec bash"

echo "5. 启动PDF翻译服务 (端口: 8004)"
gnome-terminal -- bash -c "cd $(dirname "$0")/services/pdf_translation_service && python -m app.main; exec bash"

echo "6. 启动前端服务 (端口: 3000)"
gnome-terminal -- bash -c "cd $(dirname "$0")/frontend && npm run dev; exec bash"

echo
echo "所有服务正在启动中..."
echo "前端地址: http://localhost:3000"
echo "API文档地址: http://localhost:8000/docs"
echo