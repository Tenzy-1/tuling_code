# 图灵代码项目

这是一个包含多个 AI/ML 相关项目的代码仓库，涵盖了 Agent、RAG、Prompt 工程、HuggingFace 模型使用等多个领域的实践代码。

## 📁 项目结构

```
tuling_code/
├── agent/                    # Agent 相关代码
│   ├── day01/               # Agent 基础操作（模型下载、快速入门、代理、工作流等）
│   └── day02/               # Agent 高级功能（节点解析器、向量存储、Redis 缓存等）
├── HuggingFace_module/       # HuggingFace 模型和工具使用示例
│   ├── 1-API_test/          # API 测试
│   ├── 2-transformer_test/   # Transformer 模型测试（GPT2、BERT）
│   ├── 3-datasets_test/     # 数据集测试
│   ├── 5-pytorch_bert/      # PyTorch BERT 实现
│   ├── 6-change_data_and_comment_analysis/  # 微博数据分析
│   └── 7-processing_long_text/  # 长文本处理
├── RAG_project/             # RAG（检索增强生成）项目
│   ├── day01/               # 文本分割和向量嵌入
│   ├── day02/               # 向量数据库和 RAG 实现
│   ├── day03/               # LangChain 高级应用
│   ├── day05/               # 链和智能体
│   ├── day06/               # 工具和记忆功能
│   └── day08/               # 索引策略
├── prompt_project/          # Prompt 工程相关项目
│   ├── day3-大模型核心原理/  # 大模型基础使用
│   ├── day4-prompt原理与调优/ # Prompt 优化技巧
│   └── day5-prompt实战/     # 实际应用案例（会议纪要、影视推荐、SQL生成等）
├── commodity_information/   # 商品信息爬虫（1688）
└── jd/                      # 京东商品信息获取
```

## 🚀 环境要求

- Python 3.8+
- pip 或 conda 包管理器

## 📦 主要依赖

### 核心框架
- `transformers` - HuggingFace 模型库
- `langchain` / `langchain-community` / `langchain-openai` - LangChain 框架
- `torch` - PyTorch 深度学习框架

### API 和模型
- `openai` / `dashscope` - 大模型 API
- `tavily-python` - 搜索工具
- `langsmith` - LangChain 监控和调试

### 向量数据库和存储
- `chromadb` - 向量数据库
- `redis` - Redis 作为向量存储和缓存
- `faiss-cpu` / `faiss-gpu` - Facebook AI 相似性搜索

### 数据处理
- `pandas` - 数据处理
- `numpy` - 数值计算
- `python-dotenv` - 环境变量管理

### 其他工具
- `requests` - HTTP 请求
- `beautifulsoup4` - HTML 解析
- `pymysql` - MySQL 数据库连接

## ⚙️ 环境配置

### 1. 克隆仓库

```bash
git clone https://github.com/YOUR_USERNAME/tuling_code.git
cd tuling_code
```

### 2. 安装依赖

```bash
# 创建虚拟环境（推荐）
python -m venv venv

# 激活虚拟环境
# Windows
venv\Scripts\activate
# Linux/Mac
source venv/bin/activate

# 安装依赖
pip install -r requirements.txt
```

### 3. 配置环境变量

在项目根目录创建 `.env` 文件（已添加到 .gitignore），配置以下环境变量：

```env
# 大模型 API Key
DASHSCOPE_API_KEY=your_dashscope_api_key
DASHSCOPE_BASE_URL=your_base_url

# 其他 API Key
TAVILY_API_KEY=your_tavily_api_key
LANGSMITH_API_KEY=your_langsmith_api_key
HF_TOKEN=your_huggingface_token

# 数据库配置（如需要）
DB_HOST=localhost
DB_USER=root
DB_PASSWORD=your_password
DB_NAME=your_database
DB_PORT=3306
```

### 4. 获取 API Key

- **DashScope (阿里云)**: 访问 [阿里云 DashScope](https://dashscope.console.aliyun.com/)
- **HuggingFace**: 访问 [HuggingFace Settings](https://huggingface.co/settings/tokens)
- **Tavily**: 访问 [Tavily API](https://tavily.com/)
- **LangSmith**: 访问 [LangSmith](https://smith.langchain.com/)

## 📝 使用说明

### Agent 项目

```bash
# 基础 Agent 操作
cd agent/day01
python 02-快速入门.py

# 高级功能（节点解析器、向量存储）
cd agent/day02
python 向量数据库.py
```

### RAG 项目

```bash
# 文本分割和向量嵌入
cd RAG_project/day01
python 01-句子分割.py

# 向量数据库和 RAG 实现
cd RAG_project/day02
python 11-LangChain实现RAG.py

# LangChain 链和智能体
cd RAG_project/day05
python 07-LangChain实现智能体.py
```

### Prompt 工程

```bash
# Prompt 优化示例
cd prompt_project/day4-prompt原理与调优
python 少样本提示.py

# 实际应用案例
cd prompt_project/day5-prompt实战
python 会议纪要重点提取.py
```

### HuggingFace 模型

```bash
# BERT 模型训练
cd HuggingFace_module/5-pytorch_bert
python bert_trainer.py
```

## ⚠️ 注意事项

1. **敏感信息**：请勿将 API Key、Token、Cookies、数据库密码等敏感信息提交到仓库
2. **大文件**：模型文件、数据集等大文件已通过 `.gitignore` 排除，不会上传到 GitHub
3. **环境变量**：所有 API Key 和配置信息应通过 `.env` 文件配置，不要硬编码在代码中
4. **数据库配置**：数据库连接信息应使用环境变量，避免硬编码密码
5. **Git LFS**：如果项目中有大文件需要版本控制，请使用 Git LFS

## 🔒 安全提示

- ✅ 本项目已配置 `.gitignore` 排除敏感文件
- ✅ 代码中大部分 API Key 通过 `os.getenv()` 从环境变量读取
- ⚠️ 如发现硬编码的敏感信息，请及时修改为环境变量方式
- ⚠️ 提交代码前请检查是否包含敏感信息

## 📄 许可证

本项目仅供学习交流使用。

## 🤝 贡献

欢迎提交 Issue 和 Pull Request！

## 📚 相关资源

- [LangChain 文档](https://python.langchain.com/)
- [HuggingFace 文档](https://huggingface.co/docs)
- [DashScope 文档](https://help.aliyun.com/zh/dashscope/)

---

**注意**：使用前请确保已正确配置所有必要的环境变量和依赖。

