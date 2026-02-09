"""
测试环境变量和配置加载
"""
from dotenv import load_dotenv
import os

print("=" * 60)
print("测试环境变量加载")
print("=" * 60)

# 加载 .env
load_dotenv()

# 检查环境变量
api_key = os.environ.get('ZAI_API_KEY')
model = os.environ.get('ZAI_MODEL')

print(f"\n1. Direct from environment:")
print(f"   ZAI_API_KEY: {'[OK] Configured' if api_key else '[ERROR] Not found'}")
if api_key:
    print(f"   Value: {api_key[:20]}...{api_key[-10:]}")
print(f"   ZAI_MODEL: {model if model else 'Not set'}")

# 测试配置类
print(f"\n2. From Config class:")
from config import Config
print(f"   Config.ZAI_API_KEY: {'[OK] Configured' if Config.ZAI_API_KEY else '[ERROR] Not found'}")
if Config.ZAI_API_KEY:
    print(f"   Value: {Config.ZAI_API_KEY[:20]}...{Config.ZAI_API_KEY[-10:]}")
print(f"   Config.ZAI_MODEL: {Config.ZAI_MODEL}")

# 测试Flask应用
print(f"\n3. From Flask app:")
from main import create_app
app = create_app()
with app.app_context():
    flask_key = app.config.get('ZAI_API_KEY')
    flask_model = app.config.get('ZAI_MODEL')
    print(f"   app.config['ZAI_API_KEY']: {'[OK] Configured' if flask_key else '[ERROR] Not found'}")
    if flask_key:
        print(f"   Value: {flask_key[:20]}...{flask_key[-10:]}")
    print(f"   app.config['ZAI_MODEL']: {flask_model}")

print("\n" + "=" * 60)
if api_key and Config.ZAI_API_KEY and flask_key:
    print("[SUCCESS] All configurations are normal!")
else:
    print("[ERROR] Configuration has problems!")
print("=" * 60)
