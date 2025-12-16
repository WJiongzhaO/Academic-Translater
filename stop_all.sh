#!/bin/bash

echo "停止学术翻译系统所有服务..."
echo

echo "正在停止所有Python进程..."
pkill -f "python"

echo "正在停止Node.js进程..."
pkill -f "node"

echo
echo "所有服务已停止。"