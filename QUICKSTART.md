# 快速开始指南

## 第一次使用？按照以下步骤操作：

### 第一步：安装 Python

确保已安装 Python 3.7 或更高版本
```bash
python --version
```

### 第二步：安装依赖

```bash
pip install -r requirements.txt
```

### 第三步：启动服务

**Windows 用户：**
```bash
# 方式一：双击运行
start.bat

# 方式二：命令行运行
python app.py
```

**Mac/Linux 用户：**
```bash
python app.py
```

### 第四步：测试接口

**方式一：浏览器访问**
- 打开浏览器访问：http://localhost:5000
- 健康检查：http://localhost:5000/health

**方式二：运行测试脚本**
```bash
python test_api.py
```

**方式三：使用 curl**
```bash
curl http://localhost:5000/health
```

## 项目结构说明

```
server/
├── app.py                    # 🚀 主程序入口
├── config.py                 # ⚙️ 配置文件
├── requirements.txt          # 📦 依赖包列表
├── test_api.py              # 🧪 接口测试脚本
├── start.bat                # ▶️ 启动脚本（Windows）
├── README.md                # 📖 详细文档
└── app/                     # 📁 应用模块
    ├── routes/              # 🛣️ 路由目录
    │   ├── __init__.py
    │   └── api_routes.py    # 📡 API 接口定义
    ├── models/              # 💾 数据模型（预留）
    ├── templates/           # 🎨 模板文件（预留）
    └── static/              # 📄 静态文件（预留）
```

## 可用的接口

| 接口 | 方法 | 描述 |
|------|------|------|
| `/health` | GET | 健康检查 |
| `/` | GET | 首页信息 |
| `/api/reviews/generate` | POST | 生成点评 |
| `/api/reviews` | GET | 获取点评列表 |
| `/api/reviews/<id>` | GET | 获取单个点评 |
| `/api/users/register` | POST | 用户注册 |
| `/api/users` | GET | 获取用户列表 |
| `/api/stats` | GET | 获取统计 |
| `/api/random/recommendation` | GET | 随机推荐 |

## 常见问题

### Q: 端口 5000 被占用怎么办？
A: 修改 `app.py` 最后一行的端口号：
```python
app.run(host='0.0.0.0', port=5001, debug=True)  # 改成 5001
```

### Q: 如何停止服务？
A: 在命令行窗口按 `Ctrl + C`

### Q: 如何添加新接口？
A: 在 `app/routes/api_routes.py` 中添加新的路由函数，参考已有接口的写法。

### Q: 数据会保存吗？
A: 当前版本使用内存存储，重启服务后数据会清空。需要持久化请集成数据库。

## 下一步

- 📖 阅读完整的 [README.md](README.md) 了解更多细节
- 🔧 查看 [app/routes/api_routes.py](app/routes/api_routes.py) 学习接口写法
- 🧪 运行 [test_api.py](test_api.py) 测试所有接口

## 需要帮助？

遇到问题请检查：
1. ✅ Python 版本是否正确
2. ✅ 是否安装了所有依赖包
3. ✅ 端口是否被占用
4. ✅ 防火墙是否阻止了连接
