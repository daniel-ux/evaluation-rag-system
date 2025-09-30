# Text2SQL评估系统

基于LLM的Text2SQL准确率评估工具，使用Ragas框架进行RAG评估，提供Web界面进行交互式评估。

## 功能特性

- **单个SQL评估**: 输入问题和预测SQL，与标准SQL进行对比评估
- **批量评估**: 使用测试数据集进行批量SQL准确率评估
- **多种评估指标**:
  - SQL完全匹配率
  - 语义相似度（基于LLM）
  - 忠实度评估（Ragas）
  - 答案相关性评估（Ragas）
- **现代化Web界面**: 基于Vue.js的响应式界面
- **RESTful API**: 完整的后端API服务

## 项目结构

```
rag-project03-raggs/
├── backend/
│   ├── app.py              # Flask后端服务
│   ├── data.json           # 测试数据集
│   ├── test.py             # 原始Ragas测试代码
│   ├── requirements.txt    # Python依赖
│   └── env_example.txt     # 环境变量示例
├── frontend/
│   ├── public/
│   │   └── index.html      # HTML模板
│   ├── src/
│   │   ├── App.vue         # 主应用组件
│   │   ├── main.js         # 应用入口
│   │   └── styles/
│   │       └── main.css    # 全局样式
│   ├── package.json        # 前端依赖配置
│   ├── webpack.config.js   # Webpack配置
│   ├── .babelrc           # Babel配置
│   ├── start.js           # 前端启动脚本
│   └── README.md          # 前端说明
├── start_backend.py        # 后端启动脚本
├── start_frontend.py       # 前端启动脚本
├── start_all.py           # 完整启动脚本
├── test_api.py            # API测试脚本
└── README.md              # 项目说明
```

## 快速开始

### 1. 环境准备

确保已安装Python 3.8+和Node.js 14+。

### 2. 配置环境变量

创建 `backend/.env` 文件：

```bash
# 复制环境变量模板
cp backend/env_example.txt backend/.env
```

编辑 `backend/.env` 文件，设置你的OpenAI API密钥：

```
OPENAI_API_KEY=your_openai_api_key_here
FLASK_ENV=development
FLASK_DEBUG=True
```

### 3. 启动服务

#### 方法1: 一键启动所有服务（推荐）

```bash
python start_all.py
```

这将自动安装所有依赖并启动后端和前端服务。

#### 方法2: 分别启动服务

**启动后端：**
```bash
python start_backend.py
```

**启动前端：**
```bash
python start_frontend.py
```

#### 方法3: 手动启动

**后端：**
```bash
cd backend
pip install -r requirements.txt
python app.py
```

**前端：**
```bash
cd frontend
npm install
npm run serve
```

### 4. 访问应用

- **后端API**: http://localhost:5000
- **前端界面**: http://localhost:8080
- **API文档**: http://localhost:5000/api/health

## API接口

### 1. 获取测试数据
```
GET /api/test-data
```

### 2. 单个SQL评估
```
POST /api/evaluate-sql
Content-Type: application/json

{
  "question": "问题描述",
  "predicted_sql": "预测的SQL语句",
  "ground_truth_sql": "标准SQL语句"
}
```

### 3. 批量评估
```
POST /api/evaluate-batch
Content-Type: application/json

{
  "evaluations": [
    {
      "question": "问题1",
      "predicted_sql": "预测SQL1",
      "ground_truth_sql": "标准SQL1"
    },
    ...
  ]
}
```

### 4. 健康检查
```
GET /api/health
```

## 评估指标说明

### 1. SQL准确率
- **完全匹配**: 预测SQL与标准SQL完全一致
- **语义相似度**: 使用LLM评估两个SQL语句的语义相似性（0-1分数）

### 2. RAGAS评估指标
- **忠实度 (Faithfulness)**: 评估生成的答案是否忠实于上下文内容
- **答案相关性 (Answer Relevancy)**: 评估生成的答案与问题的相关程度
  - 支持开源模型（all-MiniLM-L6-v2）
  - 支持OpenAI模型（text-embedding-ada-002）

## 测试数据集

项目包含一个Sakila数据库的Text2SQL测试数据集，包含：
- 演员管理相关SQL
- 电影管理相关SQL
- 客户管理相关SQL
- 库存管理相关SQL
- 租赁管理相关SQL
- 支付管理相关SQL
- 员工管理相关SQL
- 商店管理相关SQL

## 技术栈

### 后端
- **Flask**: Web框架
- **Ragas**: RAG评估框架
- **LangChain**: LLM集成
- **OpenAI**: GPT模型
- **HuggingFace**: 开源嵌入模型

### 前端
- **Vue.js 3**: 前端框架
- **Element Plus**: UI组件库
- **Axios**: HTTP客户端
- **原生CSS**: 样式设计

## 使用说明

1. **单个评估**: 在"单个SQL评估"区域输入问题和SQL语句，点击"开始评估"
2. **批量评估**: 在"测试数据集"区域加载数据，选择要评估的项目，点击"评估选中项"
3. **查看结果**: 评估完成后查看详细的评估指标和分数

## 注意事项

1. 确保OpenAI API密钥有效且有足够的额度
2. 首次运行时会下载HuggingFace模型，需要网络连接
3. LLM评估可能需要较长时间，请耐心等待
4. 建议在开发环境中使用，生产环境需要额外的安全配置

## 故障排除

### 常见问题

1. **依赖安装失败**
   ```bash
   pip install --upgrade pip
   pip install -r backend/requirements.txt
   ```

2. **OpenAI API错误**
   - 检查API密钥是否正确
   - 确认API额度是否充足
   - 检查网络连接

3. **模型下载失败**
   - 确保网络连接正常
   - 可能需要配置代理

4. **前端无法连接后端**
   - 确认后端服务已启动
   - 检查端口是否被占用
   - 确认CORS配置正确

## 开发计划

- [ ] 添加更多评估指标
- [ ] 支持更多数据库类型
- [ ] 添加评估结果导出功能
- [ ] 优化评估性能
- [ ] 添加用户认证系统

## 许可证

MIT License
