"""
API 接口测试脚本
用于快速测试所有接口是否正常工作
"""

import requests
import json

BASE_URL = 'http://localhost:5000'


def print_response(response, title):
    """打印响应结果"""
    print(f'\n{"="*20} {title} {"="*20}')
    print(f'状态码: {response.status_code}')
    print(f'响应内容: {json.dumps(response.json(), ensure_ascii=False, indent=2)}')


def test_health_check():
    """测试健康检查"""
    response = requests.get(f'{BASE_URL}/health')
    print_response(response, '健康检查')


def test_index():
    """测试首页"""
    response = requests.get(f'{BASE_URL}/')
    print_response(response, '首页信息')


def test_generate_review():
    """测试生成点评"""
    data = {
        'restaurant_type': '咖啡奶茶',
        'restaurant_name': '星巴克',
        'special_dishes': '拿铁咖啡、提拉米苏',
        'style': '小红书风',
        'word_count': 200,
        'keywords': ['环境优雅', '服务热情']
    }
    response = requests.post(f'{BASE_URL}/api/reviews/generate', json=data)
    print_response(response, '生成点评')
    return response.json()


def test_get_reviews():
    """测试获取点评列表"""
    response = requests.get(f'{BASE_URL}/api/reviews')
    print_response(response, '获取点评列表')


def test_get_review_detail(review_id):
    """测试获取单个点评"""
    response = requests.get(f'{BASE_URL}/api/reviews/{review_id}')
    print_response(response, f'获取点评详情 (ID: {review_id})')


def test_register_user():
    """测试用户注册"""
    import random
    data = {
        'username': f'testuser_{random.randint(1000, 9999)}',
        'email': f'test{random.randint(1000, 9999)}@example.com',
        'password': '123456'
    }
    response = requests.post(f'{BASE_URL}/api/users/register', json=data)
    print_response(response, '用户注册')


def test_get_users():
    """测试获取用户列表"""
    response = requests.get(f'{BASE_URL}/api/users')
    print_response(response, '获取用户列表')


def test_get_stats():
    """测试获取统计数据"""
    response = requests.get(f'{BASE_URL}/api/stats')
    print_response(response, '获取统计数据')


def test_random_recommendation():
    """测试随机推荐"""
    response = requests.get(f'{BASE_URL}/api/random/recommendation')
    print_response(response, '随机推荐餐厅')


def main():
    """运行所有测试"""
    print('🚀 开始测试 Flask API 接口...\n')

    try:
        # 基础测试
        test_health_check()
        test_index()

        # 点评相关测试
        review_result = test_generate_review()
        test_get_reviews()

        if review_result.get('success'):
            review_id = review_result['data']['id']
            test_get_review_detail(review_id)

        # 用户相关测试
        test_register_user()
        test_get_users()

        # 统计和推荐
        test_get_stats()
        test_random_recommendation()

        print('\n' + '='*60)
        print('✅ 所有测试完成！')
        print('='*60)

    except requests.exceptions.ConnectionError:
        print('❌ 错误：无法连接到服务器')
        print('请确保 Flask 服务正在运行 (python app.py)')
    except Exception as e:
        print(f'❌ 测试出错: {str(e)}')


if __name__ == '__main__':
    main()
