# Flask API 服务端

一个基于 Flask 框架的 RESTful API 服务端示例项目。

## 项目特点

- ✅ 清晰的项目结构
- ✅ RESTful API 设计
- ✅ CORS 跨域支持
- ✅ 完整的示例接口
- ✅ 友好的中文注释
- ✅ 环境配置管理

## 目录结构

```
server/
├── app.py                    # 应用入口文件
├── config.py                 # 配置文件
├── requirements.txt          # 依赖包列表
├── README.md                 # 项目说明文档
└── app/                      # 应用模块
    ├── routes/               # 路由模块
    │   ├── __init__.py
    │   └── api_routes.py     # API 接口定义
    ├── models/               # 数据模型（预留）
    ├── templates/            # 模板文件（预留）
    └── static/               # 静态文件（预留）
```

## 快速开始

### 1. 安装依赖

```bash
# 安装所有依赖包
pip install -r requirements.txt
```

### 2. 运行服务

```bash
# 方式一：直接运行
python app.py

# 方式二：使用 Flask 命令
set FLASK_APP=app.py
flask run
```

服务将在 `http://localhost:5000` 启动。

### 3. 测试接口

在浏览器或使用工具（如 Postman）访问以下接口：

#### 健康检查
```
GET http://localhost:5000/health
```

#### API 文档信息
```
GET http://localhost:5000/
```

## API 接口说明

### 基础信息

- **Base URL**: `http://localhost:5000/api`
- **Content-Type**: `application/json`
- **字符编码**: `UTF-8`

### 接口列表

#### 1. 生成餐厅点评
```http
POST /api/reviews/generate
Content-Type: application/json

{
  "restaurant_type": "咖啡奶茶",
  "restaurant_name": "星巴克",
  "special_dishes": "拿铁咖啡、提拉米苏",
  "style": "小红书风",
  "word_count": 200,
  "keywords": ["环境优雅", "服务热情"]
}
```

**响应示例：**
```json
{
  "success": true,
  "data": {
    "id": 1,
    "restaurant_name": "星巴克",
    "restaurant_type": "咖啡奶茶",
    "style": "小红书风",
    "content": "今天来到星巴克，体验真的太棒了！🌟...",
    "created_at": "2024-01-19T10:00:00"
  }
}
```

#### 2. 获取所有点评
```http
GET /api/reviews?limit=10&restaurant_type=咖啡奶茶
```

**查询参数：**
- `limit`: 返回数量限制（可选）
- `restaurant_type`: 餐厅类型筛选（可选）

#### 3. 获取单个点评详情
```http
GET /api/reviews/1
```

#### 4. 用户注册
```http
POST /api/users/register
Content-Type: application/json

{
  "username": "testuser",
  "email": "test@example.com",
  "password": "123456"
}
```

#### 5. 获取用户列表
```http
GET /api/users
```

#### 6. 获取数据统计
```http
GET /api/stats
```

#### 7. 随机推荐餐厅
```http
GET /api/random/recommendation
```

## 使用示例

### 使用 curl 测试

```bash
# 生成点评
curl -X POST http://localhost:5000/api/reviews/generate \
  -H "Content-Type: application/json" \
  -d "{\"restaurant_type\":\"咖啡奶茶\",\"restaurant_name\":\"星巴克\",\"style\":\"小红书风\"}"

# 获取点评列表
curl http://localhost:5000/api/reviews

# 用户注册
curl -X POST http://localhost:5000/api/users/register \
  -H "Content-Type: application/json" \
  -d "{\"username\":\"test\",\"email\":\"test@example.com\",\"password\":\"123456\"}"
```

### 使用 Python requests 测试

```python
import requests

# 生成点评
response = requests.post('http://localhost:5000/api/reviews/generate', json={
    'restaurant_type': '咖啡奶茶',
    'restaurant_name': '星巴克',
    'style': '小红书风'
})
print(response.json())

# 获取点评列表
response = requests.get('http://localhost:5000/api/reviews')
print(response.json())
```

## 响应格式

### 成功响应
```json
{
  "success": true,
  "data": { ... },
  "message": "操作成功"
}
```

### 错误响应
```json
{
  "success": false,
  "error": "错误信息"
}
```

**HTTP 状态码：**
- `200`: 成功
- `201`: 创建成功
- `400`: 请求参数错误
- `404`: 资源不存在
- `500`: 服务器内部错误

## 开发说明

### 添加新接口

1. 在 `app/routes/api_routes.py` 中添加新的路由函数
2. 使用 `@api_bp.route` 装饰器定义路由

```python
@api_bp.route('/your-endpoint', methods=['GET', 'POST'])
def your_function():
    # 你的逻辑
    return jsonify({'success': True, 'data': result})
```

### 修改配置

编辑 `config.py` 文件中的配置类，或在 `app.py` 中修改：

```python
app = create_app(config_class=DevelopmentConfig)  # 开发环境
app = create_app(config_class=ProductionConfig)   # 生产环境
```

## 环境变量

你可以通过环境变量来配置应用：

```bash
# Windows
set SECRET_KEY=your-secret-key

# Linux/Mac
export SECRET_KEY=your-secret-key
```

## 常见问题

### 1. 端口被占用
修改 `app.py` 中的端口号：
```python
app.run(host='0.0.0.0', port=5001, debug=True)
```

### 2. CORS 跨域问题
项目已配置 Flask-CORS，如果仍有问题，检查 `config.py` 中的 CORS 配置。

### 3. 中文乱码
确保请求头包含正确的字符编码：
```
Content-Type: application/json; charset=utf-8
```

## 进阶功能建议

- [ ] 集成数据库（SQLite/MySQL/PostgreSQL）
- [ ] 添加用户认证（JWT）
- [ ] 添加日志记录
- [ ] 添加单元测试
- [ ] 使用 Blueprint 组织更多路由
- [ ] 添加 API 文档（Swagger）
- [ ] 添加数据验证（Marshmallow）
- [ ] 添加限流和安全防护

## 作者

niruiqing

## 许可证

MIT
