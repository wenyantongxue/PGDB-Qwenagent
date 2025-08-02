# PostgreSQL Agent with MCP

🚀 一个基于 Qwen Agent 和 Model Context Protocol (MCP) 的智能 PostgreSQL 数据库助手

## 🌟 特性

- ✅ **智能对话**: 用自然语言查询和管理 PostgreSQL 数据库
- ✅ **图形界面**: 基于 Web 的聊天界面，类似 ChatGPT 体验
- ✅ **MCP 集成**: 使用 Model Context Protocol 标准连接数据库
- ✅ **多种模式**: 支持图形界面、命令行交互和快速测试
- ✅ **智能工具**: 自动列表表、查看结构、执行查询、获取注释

## 🛠️ 功能

### 数据库工具
- `list_tables` - 列出数据库中的所有表
- `describe_table` - 查看表结构和字段信息
- `get_table_comment` - 获取表和字段的注释
- `query_database` - 执行自定义 SQL 查询

### 交互模式
- **图形界面** (默认) - Web 聊天界面
- **命令行交互** - 终端对话模式
- **快速测试** - 单次查询测试

## 🚀 快速开始

### 环境要求

- Python 3.12+
- PostgreSQL 数据库
- UV 包管理器 (推荐)

### 安装

1. **克隆项目**
```bash
git clone <repository-url>
cd qwenagent
```

2. **安装依赖**
```bash
uv sync
```

3. **配置环境变量**

复制环境配置文件并修改:
```bash
cp env.example .env
```

编辑 `.env` 文件，填入你的实际配置:
```bash
# 数据库配置
DB_HOST=localhost
DB_PORT=5432
DB_NAME=your_database
DB_USER=your_username
DB_PASSWORD=your_password

# LLM API 配置
LLM_MODEL=your_model
LLM_API_BASE=your_endpoint
LLM_API_KEY=your_api_key
```

### 使用方法

#### 启动图形界面 (推荐)
```bash
python qwen_pgsql_agent.py
```
或
```bash
python qwen_pgsql_agent.py gui
```

#### 命令行交互模式
```bash
python qwen_pgsql_agent.py tui
```

#### 快速测试
```bash
python qwen_pgsql_agent.py test
```

## 📝 使用示例

### 图形界面示例

启动后，你可以在 Web 界面中输入:

- "列出数据库中的所有表"
- "查看 users 表的结构"
- "统计每个表的记录数量"
- "查询用户表中最近注册的 10 个用户"
- "分析数据库的表结构"

### 命令行示例

```bash
👤 用户问题: 列出所有表
🤖 回答: 数据库中包含以下表：
- users
- products
- orders
...
```

## 🧪 测试 MCP 服务

你可以使用 MCP Inspector 单独测试 PostgreSQL 服务：

```bash
# 安装 MCP Inspector
npm install -g @modelcontextprotocol/inspector

# 测试服务
npx @modelcontextprotocol/inspector python pgsql_service.py
```

## 📁 项目结构

```
qwenagent/
├── README.md                 # 项目说明
├── LICENSE                   # 开源协议
├── pyproject.toml           # 项目配置和依赖
├── requirements.txt         # pip 依赖列表
├── .gitignore              # Git 忽略文件
├── env.example             # 环境变量示例
├── pgsql_service.py        # PostgreSQL MCP 服务
├── qwen_pgsql_agent.py     # 主应用程序
└── test_simple.py          # 数据库连接测试
```

## ⚙️ 配置

所有配置都通过 `.env` 文件管理，必须配置以下项目：

```bash
# 数据库配置 (必需)
DB_HOST=localhost
DB_PORT=5432
DB_NAME=your_database
DB_USER=your_username
DB_PASSWORD=your_password

# LLM API 配置 (必需)
LLM_MODEL=your_model
LLM_API_BASE=your_endpoint
LLM_API_KEY=your_api_key

# 应用配置 (可选)
DEBUG=false
LOG_LEVEL=INFO
```

## 📄 许可证

本项目采用 MIT 许可证 - 查看 [LICENSE](LICENSE) 文件了解详情。

---

**即刻体验智能数据库助手！** 🎉