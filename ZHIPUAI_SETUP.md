# 智谱AI集成使用指南

## 🎉 恭喜！智谱AI已成功集成

您的Flask服务已成功集成智谱AI大模型，现在可以生成真实的餐厅点评内容了！

## 📋 快速开始

### 第一步：获取API Key

1. 访问 [智谱AI开放平台](https://bigmodel.cn)
2. 注册并登录账户
3. 进入 [API Keys管理页面](https://bigmodel.cn/usercenter/proj-mgmt/apikeys)
4. 创建新的API Key
5. 复制API Key备用

### 第二步：配置环境变量

**Windows用户：**
```bash
# 在命令行中设置（临时）
set ZAI_API_KEY=your_api_key_here

# 或创建 .env 文件（永久）
# 复制 .env.example 为 .env，然后填入你的API Key
```

**Linux/Mac用户：**
```bash
# 在命令行中设置（临时）
export ZAI_API_KEY=your_api_key_here

# 或添加到 ~/.bashrc 或 ~/.zshrc（永久）
echo 'export ZAI_API_KEY=your_api_key_here' >> ~/.bashrc
source ~/.bashrc
```

### 第三步：安装依赖

```bash
pip install -r requirements.txt
```

### 第四步：启动服务

```bash
python app.py
```

服务将在 http://localhost:5000 启动

## 🧪 测试接口

### 方法1：使用curl测试

```bash
curl -X POST http://localhost:5000/api/reviews/generate \
  -H "Content-Type: application/json" \
  -d '{
    "restaurant_type": "咖啡奶茶",
    "restaurant_name": "星巴克",
    "special_dishes": "拿铁咖啡、提拉米苏",
    "style": "小红书风",
    "word_count": 200,
    "keywords": ["环境优雅", "服务热情"]
  }'
```

### 方法2：使用Python测试

```python
import requests

response = requests.post('http://localhost:5000/api/reviews/generate', json={
    'restaurant_type': '火锅',
    'restaurant_name': '海底捞',
    'special_dishes': '虾滑、毛肚',
    'style': '简单粗暴',
    'word_count': 150,
    'keywords': ['服务好', '食材新鲜']
})

print(response.json())
```

### 方法3：使用test_api.py脚本

我们已更新了测试脚本，可以直接运行：

```bash
python test_api.py
```

## 🎨 支持的风格

### 1. 小红书风
活泼可爱，多表情符号，适合年轻用户群体

```json
{
  "style": "小红书风",
  "keywords": ["打卡", "颜值高"]
}
```

**特点：**
- 多用表情符号（✨🌟💕😋）
- 使用网络流行语
- 感染力强，适合社交媒体

### 2. 简单粗暴
直接有力，少废话，直击重点

```json
{
  "style": "简单粗暴"
}
```

**特点：**
- 简短有力
- 直截了当
- 不绕弯子

### 3. 文艺随笔
优美细腻，有文采，注重情感表达

```json
{
  "style": "文艺随笔",
  "keywords": ["氛围感", "治愈"]
}
```

**特点：**
- 语言优美
- 情感细腻
- 有文化底蕴

### 4. 专业严谨
客观专业，有深度，从多维度评价

```json
{
  "style": "专业严谨"
}
```

**特点：**
- 客观分析
- 多维度评价
- 专业视角

### 5. 简短有力
极简风格，字字珠玑，一目了然

```json
{
  "style": "简短有力",
  "word_count": 100
}
```

**特点：**
- 极简风格
- 节奏明快
- 重点突出

## 📊 API参数说明

### 必填参数

| 参数 | 类型 | 说明 | 示例 |
|------|------|------|------|
| `restaurant_type` | string | 餐厅类型 | "咖啡奶茶"、"火锅"、"日料" |
| `restaurant_name` | string | 餐厅名称 | "星巴克"、"海底捞" |

### 可选参数

| 参数 | 类型 | 说明 | 默认值 | 示例 |
|------|------|------|--------|------|
| `special_dishes` | string | 特色菜品描述 | "" | "拿铁咖啡、提拉米苏" |
| `style` | string | 点评风格 | "小红书风" | "简单粗暴" |
| `word_count` | int | 期望字数 | 200 | 150 |
| `keywords` | array | 关键词列表 | [] | ["环境优雅", "服务好"] |

## 🔧 配置选项

### 模型选择

在 `.env` 文件中配置：

```bash
# 免费模型，速度快（推荐）
ZAI_MODEL=glm-4-flash

# 付费模型，性价比高
ZAI_MODEL=glm-4-air

# 付费模型，能力最强
ZAI_MODEL=glm-4-plus
```

### 查看API Key

```bash
# Windows
echo %ZAI_API_KEY%

# Linux/Mac
echo $ZAI_API_KEY
```

## ⚠️ 常见问题

### 1. 错误：未设置API Key

**错误信息：**
```json
{
  "success": false,
  "error": "服务配置错误：未设置智谱AI API Key"
}
```

**解决方法：**
- 检查环境变量 `ZAI_API_KEY` 是否已设置
- 确保API Key格式正确（格式：`id.secret`）

### 2. 错误：AI生成失败

**可能原因：**
- API Key无效或已过期
- 网络连接问题
- API调用额度不足

**解决方法：**
- 验证API Key是否有效
- 检查网络连接
- 查看智谱AI平台的额度使用情况

### 3. 生成速度慢

**优化建议：**
- 使用 `glm-4-flash` 模型（最快）
- 减少 `word_count` 参数
- 检查网络连接

### 4. 生成内容不理想

**优化建议：**
- 调整 `style` 参数
- 优化 `keywords` 关键词
- 增加 `word_count` 字数
- 尝试不同的模型

## 📈 监控和限额

### 查看使用量

登录智谱AI开放平台查看：
- API调用次数
- Token使用量
- 剩余额度

### 限额管理

- 免费模型有调用限额
- 付费模型根据套餐不同有不同的额度
- 建议添加使用量监控和告警

## 🚀 进阶功能

### 流式生成（未来支持）

```python
# 即将支持的流式生成功能
for chunk in ai_service.generate_review_stream(...):
    print(chunk, end='')
```

### 自定义提示词

可以在 `app/services/zhipuai_service.py` 中修改 `STYLE_PROMPTS` 来自定义提示词模板。

## 📞 技术支持

如有问题，请参考：
- 智谱AI官方文档：https://open.bigmodel.cn/dev/api
- 项目README.md
- QUICKSTART.md

## 🎓 代码示例

### 完整的请求示例

```python
import requests
import json

url = 'http://localhost:5000/api/reviews/generate'

data = {
    "restaurant_type": "咖啡奶茶",
    "restaurant_name": "瑞幸咖啡",
    "special_dishes": "生椰拿铁、酱香拿铁",
    "style": "小红书风",
    "word_count": 200,
    "keywords": ["性价比高", "新品不断", "适合上班族"]
}

response = requests.post(url, json=data)

if response.status_code == 200:
    result = response.json()
    if result['success']:
        print("生成成功！")
        print(result['data']['content'])
    else:
        print("生成失败：", result['error'])
else:
    print("请求失败：", response.status_code)
```

---

祝使用愉快！🎉
