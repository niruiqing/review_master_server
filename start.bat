@echo off
echo ====================================
echo Flask API 服务启动脚本
echo ====================================
echo.

echo 正在启动 Flask 服务...
echo 服务地址: http://localhost:5000
echo 按 Ctrl+C 停止服务
echo.

venv\Scripts\python.exe main.py
