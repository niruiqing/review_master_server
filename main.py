"""
Flask 主应用文件
这是应用程序的入口点
"""

from dotenv import load_dotenv

# ⚠️ 重要：必须在导入 Config 之前加载环境变量
load_dotenv()

from flask import Flask
from flask_cors import CORS
from config import Config


def create_app(config_class=Config):
    """
    应用工厂函数
    创建并配置 Flask 应用实例
    """
    app = Flask(__name__)
    app.config.from_object(config_class)

    # 启用 CORS，允许跨域请求
    CORS(app)

    # 注册蓝图（路由模块）
    from app.routes import api_bp
    app.register_blueprint(api_bp, url_prefix='/api')

    # 健康检查接口
    @app.route('/health')
    def health():
        return {'status': 'ok', 'message': '服务运行正常'}

    # 根路径
    @app.route('/')
    def index():
        return {
            'message': '欢迎使用 Flask API 服务',
            'version': '1.0.0',
            'docs': '/api/docs'
        }

    return app


# 创建应用实例
app = create_app()


if __name__ == '__main__':
    # 开发环境运行
    app.run(
        host='0.0.0.0',
        port=5000,
        debug=True,
        use_reloader=False  # 禁用自动重载，避免 Windows 路径问题
    )
