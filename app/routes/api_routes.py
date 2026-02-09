"""
API 路由文件
包含所有 API 接口的定义
"""

from flask import request, jsonify, current_app
from app.routes import api_bp
from app.services.zhipuai_service import ZhipuAIService
import os


# ==================== 配置检查接口 ====================
@api_bp.route('/config/check', methods=['GET'])
def check_config():
    """
    检查配置是否正确加载
    GET /api/config/check
    """
    return jsonify({
        'success': True,
        'config': {
            'ZAI_API_KEY': {
                'exists': bool(current_app.config.get('ZAI_API_KEY')),
                'value': f"{current_app.config.get('ZAI_API_KEY', '')[:20]}..." if current_app.config.get('ZAI_API_KEY') else None
            },
            'ZAI_MODEL': current_app.config.get('ZAI_MODEL'),
            'ENV_FILE_LOADED': bool(os.environ.get('ZAI_API_KEY'))
        }
    }), 200


# ==================== 获取餐厅信息 ====================
@api_bp.route('/restaurant/info', methods=['POST'])
def get_restaurant_info():
    """
    根据餐厅名称获取餐厅信息（菜系、分类）
    POST /api/restaurant/info

    请求体示例:
    {
        "restaurant_name": "海底捞火锅"
    }

    返回示例:
    {
        "success": true,
        "data": {
            "restaurant_name": "海底捞火锅",
            "cuisine_type": "川菜",
            "category": "火锅"
        }
    }
    """
    try:
        data = request.get_json()

        # 验证必填字段
        if 'restaurant_name' not in data:
            return jsonify({
                'success': False,
                'error': '缺少必填字段: restaurant_name'
            }), 400

        restaurant_name = data['restaurant_name'].strip()

        # 验证餐厅名称不为空
        if not restaurant_name:
            return jsonify({
                'success': False,
                'error': '餐厅名称不能为空'
            }), 400

        # 检查API Key是否配置
        api_key = current_app.config.get('ZAI_API_KEY')
        if not api_key:
            return jsonify({
                'success': False,
                'error': '服务配置错误：未设置智谱AI API Key，请联系管理员或检查环境变量 ZAI_API_KEY'
            }), 500

        # 调用AI服务获取餐厅信息
        try:
            ai_service = ZhipuAIService(
                api_key=api_key,
                model=current_app.config.get('ZAI_MODEL', 'glm-4-flash')
            )

            restaurant_info = ai_service.get_restaurant_info(
                restaurant_name=restaurant_name
            )

        except Exception as ai_error:
            return jsonify({
                'success': False,
                'error': f'AI获取餐厅信息失败: {str(ai_error)}'
            }), 500

        # 返回结果
        return jsonify({
            'success': True,
            'data': {
                'restaurant_name': restaurant_name,
                'cuisine_type': restaurant_info['cuisine_type'],
                'category': restaurant_info['category'],
                'special_dishes': restaurant_info['special_dishes']
            }
        }), 200

    except Exception as e:
        return jsonify({
            'success': False,
            'error': f'获取餐厅信息失败: {str(e)}'
        }), 500


# ==================== 生成餐厅点评 ====================
@api_bp.route('/reviews/generate', methods=['POST'])
def generate_review():
    """
    生成餐厅点评
    POST /api/reviews/generate

    请求体示例:
    {
        "restaurant_type": "咖啡奶茶",
        "restaurant_name": "星巴克",
        "cuisine_type": "西式快餐",
        "special_dishes": "拿铁咖啡、提拉米苏",
        "style": "小红书风",
        "word_count": 200,
        "keywords": ["环境优雅", "服务热情"]
    }

    支持的风格：
    - 小红书风：活泼可爱，多表情符号
    - 简单粗暴：直接有力，少废话
    - 文艺随笔：优美细腻，有文采
    - 专业严谨：客观专业，有深度
    - 简短有力：极简风格，字字珠玑
    """
    try:
        data = request.get_json()

        # 验证必填字段
        required_fields = ['restaurant_type', 'restaurant_name']
        for field in required_fields:
            if field not in data:
                return jsonify({
                    'success': False,
                    'error': f'缺少必填字段: {field}'
                }), 400

        # 获取参数
        restaurant_type = data['restaurant_type']
        restaurant_name = data['restaurant_name']
        cuisine_type = data.get('cuisine_type', None)  # 菜系参数（可选）
        special_dishes = data.get('special_dishes', '')
        style = data.get('style', '小红书风')
        word_count = data.get('word_count', 200)
        keywords = data.get('keywords', [])

        # 检查API Key是否配置
        api_key = current_app.config.get('ZAI_API_KEY')
        if not api_key:
            return jsonify({
                'success': False,
                'error': '服务配置错误：未设置智谱AI API Key，请联系管理员或检查环境变量 ZAI_API_KEY'
            }), 500

        # 调用AI服务生成点评
        try:
            ai_service = ZhipuAIService(
                api_key=api_key,
                model=current_app.config.get('ZAI_MODEL', 'glm-4-flash')
            )

            review_content = ai_service.generate_review(
                restaurant_type=restaurant_type,
                restaurant_name=restaurant_name,
                special_dishes=special_dishes,
                style=style,
                word_count=word_count,
                keywords=keywords,
                cuisine_type=cuisine_type
            )

        except Exception as ai_error:
            return jsonify({
                'success': False,
                'error': f'AI生成失败: {str(ai_error)}'
            }), 500

        # 返回结果
        review = {
            'restaurant_name': restaurant_name,
            'restaurant_type': restaurant_type,
            'cuisine_type': cuisine_type,
            'style': style,
            'content': review_content
        }

        return jsonify({
            'success': True,
            'data': review
        }), 200

    except Exception as e:
        return jsonify({
            'success': False,
            'error': f'生成点评失败: {str(e)}'
        }), 500
