# Tent OS —— 去AI化的智能体内核

> **补全，而非增强**。消除AI的"非人感"——不会聊着聊着就忘、不会长任务跑偏、不会只能说话不能动手。
>
> **一个 key 走天下**：只需要一个 LLM API Key，其他全部免费。

## ✨ 核心特性

| 特性 | 说明 | 成本 |
|:---|:---|:---|
| **💬 智能对话** | 多轮对话、上下文记忆、流式输出、思考过程展示 | 免费 |
| **🎙️ 语音交互** | 浏览器原生语音识别 + 语音合成，按住说话、AI 朗读回复 | 免费 |
| **🖼️ 图像理解** | 上传/粘贴图片，AI 直接看懂并回复 | 免费（复用 LLM key）|
| **🔍 Web 搜索** | DuckDuckGo 实时搜索，AI 主动查资料 | 免费 |
| **🕸️ 网页抓取** | 抓取任意网页正文，自动提取核心内容 | 免费 |
| **📅 Cron 任务** | 定时任务 + SQLite 持久化，永不丢失 | 免费 |
| **🔌 插件系统** | 自动扫描 `plugins/` 目录加载外部插件 | 免费 |
| **📨 消息渠道** | Webhook/飞书/Slack，n8n 零代码对接 | 框架免费 |
| **👨‍⚕️ Doctor 诊断** | `tent-os doctor` 一键检查系统健康 | 免费 |
| **🚀 交互式配置** | `tent-os onboard` 首次安装向导 | 免费 |
| **🔥 热重载** | `tent-os run --reload` 开发模式自动重启 | 免费 |
| **📋 实时日志** | 前端实时查看所有进程日志，支持过滤/下载 | 免费 |
| **✅ 人类审批** | 高风险操作弹窗审批，确保安全 | 免费 |

## 🏗️ 架构概览

```
┌─────────────────────────────────────────────────────────────────────────┐
│                         前端 Control UI (React 18)                        │
│  ┌─────────┐ ┌─────────┐ ┌─────────┐ ┌─────────┐ ┌─────────┐           │
│  │  聊天   │ │ 任务流  │ │  记忆   │ │  日志   │ │  配置   │           │
│  │ +语音   │ │ +审批   │ │ +规则   │ │ +实时   │ │ +SLO    │           │
│  │ +图片   │ │         │ │         │ │         │ │         │           │
│  └────┬────┘ └────┬────┘ └────┬────┘ └────┬────┘ └────┬────┘           │
│       └─────────────┴──────────┴──────────┴──────────┘                 │
│                         WebSocket / SSE / REST                          │
└─────────────────────────────────────────────────────────────────────────┘
                                    │
┌─────────────────────────────────────────────────────────────────────────┐
│                    消息总线 (NATS JetStream)                              │
└─────────────────────────────────────────────────────────────────────────┘
          ▲                    ▲                    ▲
  ┌───────┴───────┐    ┌───────┴───────┐    ┌───────┴───────┐
  │  记忆进程      │    │  治理进程      │    │  调度进程      │
  │  (海马体)      │    │  (前额叶)      │    │  (神经-肌肉)   │
  │ • 会话摄入    │    │ • Plan/Execute│    │ • Cron 调度   │
  │ • 向量检索    │    │ • 工具调用    │    │ • 任务恢复    │
  │ • 经验提取    │    │ • 人类审批    │    │ • 执行者路由  │
  └───────────────┘    └───────────────┘    └───────────────┘
```

## 🚀 快速开始

### 方式一：交互式向导（推荐新手）

```bash
pip install -e .
tent-os onboard    # 2 分钟完成所有配置
tent-os run        # 启动系统
```

打开浏览器访问 **http://localhost:8002**

### 方式二：手动配置

```bash
# 1. 启动依赖（Docker）
docker run -d --name tent-nats --rm -p 4222:4222 nats:2.11-alpine
docker run -d --name tent-redis --rm -p 6379:6379 redis:7-alpine

# 2. 配置 LLM API Key
cat > config/tent_os.yaml << 'EOF'
llm:
  provider: kimi_coding
  model: kimi-k2.6
  base_url: https://api.moonshot.cn
  api_key: sk-your-key-here
nats_url: nats://localhost:4222
redis_url: redis://localhost:6379
scheduler:
  db_path: ./tent_scheduler.db
EOF

# 3. 启动
tent-os run

# 4. 开发模式（热重载）
tent-os run --reload
```

## 🛠️ CLI 命令

```bash
tent-os init              # 初始化项目
tent-os doctor            # 系统诊断（检查 NATS/Redis/LLM/磁盘等）
tent-os onboard           # 交互式首次配置
tent-os run               # 单进程启动所有组件
tent-os run --reload      # 开发模式，文件变化自动重启
tent-os worker memory     # 单独启动记忆进程
tent-os worker governance # 单独启动治理进程
tent-os worker scheduler  # 单独启动调度进程
tent-os server            # 启动 HTTP API Server
tent-os gateway webhook   # 启动 Webhook Gateway
```

## 📡 API 端点

| 端点 | 方法 | 说明 |
|:---|:---|:---|
| `/api/v1/tasks` | POST | 提交任务 |
| `/api/v1/tasks/{id}` | GET | 查询任务状态 |
| `/api/v1/tasks/{id}/result` | GET | 等待并获取结果 |
| `/api/v1/approval/{id}` | POST | 审批任务 |
| `/api/v1/cron` | GET/POST/DELETE | Cron 任务管理 |
| `/api/v1/channels` | GET | 消息渠道列表 |
| `/api/v1/channels/{name}/webhook` | POST | 渠道 Webhook 入口 |
| `/api/v1/logs/stream` | GET | 日志实时流（SSE） |
| `/api/v1/health` | GET | 健康检查 |
| `/ws` | WebSocket | 实时通信 |
| `/ui/` | GET | Control UI |

## 📨 消息渠道（n8n 零代码对接）

Tent OS 通过 Webhook 与 n8n 对接，零代码接入飞书/Slack/微信/Discord/Telegram。

```
[飞书/Slack] → [n8n Trigger] → [n8n HTTP Request] → [Tent OS Webhook]
                                                    ↓
[飞书/Slack] ← [n8n Reply] ← [Tent OS AI 处理结果]
```

配置示例：
```bash
# 通用 Webhook（n8n 首选）
curl -X POST http://localhost:8002/api/v1/channels/webhook/webhook \
  -d '{"user_id":"u1","text":"你好"}'
```

详见 [docs/n8n-templates/README.md](docs/n8n-templates/README.md)

## 💰 "一个 key" 成本清单

| 服务 | 方案 | 成本 |
|:---|:---|:---|
| LLM | Kimi Coding / OpenAI / Claude | **需要 API Key** |
| Embedding | 纯 Python 哈希算法 | 免费 |
| 搜索 | DuckDuckGo HTML 抓取 | 免费 |
| 网页抓取 | httpx + trafilatura | 免费 |
| 语音 | 浏览器 Web Speech API | 免费 |
| 消息总线 | NATS（Docker 本地） | 免费 |
| 会话状态 | Redis（Docker 本地） | 免费 |
| 数据持久化 | SQLite | 免费 |
| 定时任务 | Cron + SQLite | 免费 |

## 📁 目录结构

```
tent_os/
├── tent_os/
│   ├── main.py           # 主入口
│   ├── cli.py            # CLI 命令行
│   ├── doctor.py         # 系统诊断
│   ├── onboarding.py     # 交互式配置向导
│   ├── hot_reload.py     # 热重载
│   ├── message_bus.py    # NATS 消息总线
│   ├── api/              # HTTP API Server + Control UI
│   │   ├── server.py     # FastAPI + WebSocket + SSE
│   │   └── ui/           # React 18 + Vite 前端
│   ├── channels/         # 消息渠道网关
│   │   ├── webhook_channel.py
│   │   ├── feishu_channel.py
│   │   └── slack_channel.py
│   ├── state/            # Redis 会话存储
│   ├── memory/           # 记忆进程 + 向量检索
│   ├── governance/       # 治理进程（Plan/Execute/Chat）
│   ├── scheduler/        # 调度进程 + Cron 持久化
│   ├── llm/              # LLM Provider 适配器
│   ├── tools/            # 工具集（搜索/抓取/...）
│   ├── plugins/          # 插件系统
│   └── skills/           # Skill 脚本
├── config/               # 配置文件
├── plugins/              # 外部插件目录
├── skills/               # Skill 脚本目录
├── workspace/            # 工作目录
├── docs/                 # 文档
└── pyproject.toml
```

## 📜 License

MIT
