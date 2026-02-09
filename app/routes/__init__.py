"""
路由模块初始化文件
"""

from flask import Blueprint

# 创建 API 蓝图
api_bp = Blueprint('api', __name__)

# 导入路由（这样它们才会被注册到蓝图上）
from app.routes import api_routes
