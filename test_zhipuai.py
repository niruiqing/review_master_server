"""
智谱AI集成测试脚本
用于验证智谱AI接口是否正常工作
"""

import requests
import json
import os

BASE_URL = 'http://localhost:5000'


def test_generate_review():
    """测试生成点评接口"""
    print('='*60)
    print('测试：生成餐厅点评')
    print('='*60)

    # 测试数据
    test_cases = [
        {
            'name': '小红书风 - 星巴克',
            'data': {
                'restaurant_type': '咖啡奶茶',
                'restaurant_name': '星巴克',
                'special_dishes': '拿铁咖啡、提拉米苏',
                'style': '小红书风',
                'word_count': 200,
                'keywords': ['环境优雅', '适合办公', '服务热情']
            }
        },
        {
            'name': '简单粗暴 - 海底捞',
            'data': {
                'restaurant_type': '火锅',
                'restaurant_name': '海底捞',
                'special_dishes': '虾滑、毛肚、牛肉卷',
                'style': '简单粗暴',
                'word_count': 150,
                'keywords': ['服务好', '食材新鲜']
            }
        },
        {
            'name': '文艺随笔 - 外婆家',
            'data': {
                'restaurant_type': '江浙菜',
                'restaurant_name': '外婆家',
                'special_dishes': '西湖醋鱼、东坡肉',
                'style': '文艺随笔',
                'word_count': 180,
                'keywords': ['怀旧', '家的味道']
            }
        }
    ]

    for i, test_case in enumerate(test_cases, 1):
        print(f'\n【测试 {i}】{test_case["name"]}')
        print('-'*60)

        try:
            response = requests.post(
                f'{BASE_URL}/api/reviews/generate',
                json=test_case['data'],
                timeout=30  # 30秒超时
            )

            print(f'状态码: {response.status_code}')

            if response.status_code == 200:
                result = response.json()
                if result.get('success'):
                    print('✅ 生成成功！')
                    print(f'\n餐厅：{result["data"]["restaurant_name"]}')
                    print(f'风格：{result["data"]["style"]}')
                    print(f'\n生成的点评：')
                    print('-'*60)
                    print(result['data']['content'])
                    print('-'*60)
                else:
                    print(f'❌ 生成失败: {result.get("error")}')
            else:
                print(f'❌ 请求失败: {response.text}')

        except requests.exceptions.Timeout:
            print('❌ 请求超时（30秒）')
        except requests.exceptions.ConnectionError:
            print('❌ 连接失败，请确保服务正在运行（python app.py）')
        except Exception as e:
            print(f'❌ 错误: {str(e)}')


def test_missing_api_key():
    """测试缺少API Key的情况"""
    print('\n' + '='*60)
    print('测试：模拟缺少API Key的情况')
    print('='*60)

    # 这个测试需要在没有设置ZAI_API_KEY的情况下运行
    print('\n提示：如果要测试缺少API Key的情况，请:')
    print('1. 取消设置环境变量 ZAI_API_KEY')
    print('2. 重启服务')
    print('3. 运行此测试')


def check_config():
    """检查配置"""
    print('='*60)
    print('配置检查')
    print('='*60)

    api_key = os.environ.get('ZAI_API_KEY')
    model = os.environ.get('ZAI_MODEL', 'glm-4-flash')

    print(f'\n模型: {model}')

    if api_key:
        print(f'API Key: {"✅ 已配置 (" + api_key[:10] + "...)" if len(api_key) > 10 else "✅ 已配置"}')
    else:
        print('API Key: ❌ 未配置')
        print('\n请设置环境变量 ZAI_API_KEY')
        print('Windows: set ZAI_API_KEY=your_api_key_here')
        print('Linux/Mac: export ZAI_API_KEY=your_api_key_here')


def main():
    """主函数"""
    print('\n🚀 智谱AI集成测试')
    print('='*60)

    # 检查配置
    check_config()

    # 测试生成点评
    test_generate_review()

    # 测试说明
    test_missing_api_key()

    print('\n' + '='*60)
    print('✅ 测试完成！')
    print('='*60)

    print('\n提示：')
    print('- 如果所有测试通过，说明智谱AI集成成功！')
    print('- 如果遇到错误，请检查:')
    print('  1. 服务是否正在运行（python app.py）')
    print('  2. API Key是否正确配置')
    print('  3. 网络连接是否正常')
    print('  4. 智谱AI额度是否充足')


if __name__ == '__main__':
    main()
