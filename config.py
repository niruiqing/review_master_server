"""
Flask 应用配置文件
"""

import os
from datetime import timedelta


class Config:
    """基础配置类"""

    # Flask 基础配置
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'dev-secret-key-change-in-production'

    # 应用配置
    DEBUG = False
    TESTING = False

    # JSON 配置
    JSON_AS_ASCII = False  # 支持中文
    JSONIFY_MIMETYPE = 'application/json; charset=utf-8'

    # CORS 配置
    CORS_HEADERS = 'Content-Type'

    # 智谱AI配置
    ZAI_API_KEY = os.environ.get('ZAI_API_KEY') or ''
    ZAI_MODEL = os.environ.get('ZAI_MODEL') or 'glm-4-flash'


class DevelopmentConfig(Config):
    """开发环境配置"""
    DEBUG = True
    ENV = 'development'


class ProductionConfig(Config):
    """生产环境配置"""
    DEBUG = False
    ENV = 'production'

    # 生产环境应该从环境变量读取
    SECRET_KEY = os.environ.get('SECRET_KEY')


class TestingConfig(Config):
    """测试环境配置"""
    TESTING = True
    DEBUG = True


# 配置字典
config = {
    'development': DevelopmentConfig,
    'production': ProductionConfig,
    'testing': TestingConfig,
    'default': DevelopmentConfig
}
