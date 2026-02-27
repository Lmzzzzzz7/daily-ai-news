---
name: daily-ai-news
description: 每日AI热点采集与推送。采集AI行业热点（包括X/Twitter），整理成结构化内容，支持发送到飞书群/私聊。触发方式：说"今日AI热点"或"每日AI新闻"。
---

# Daily AI News - 每日AI热点

## 触发方式

用户说以下任一指令时触发：
- "今日AI热点"
- "每日AI新闻"
- "AI热点"
- "每天AI热点"

## 数据来源

### 1. X (Twitter) - 通过 Grok API

使用 Grok 模型（xAI）获取 X 热门内容：
- 热门 AI 话题
- 关注的 AI 博主近期推文
- 账号列表见 `data/twitter_accounts.json`

### 2. WebSearch 搜索

使用 WebSearch 搜索：
```
# 新产品/创业公司
Product Hunt AI tools launch 2026

# 模型厂商动态
Anthropic Claude OR OpenAI GPT update 2026

# 社区讨论
Reddit ClaudeAI OR LocalLLaMA OR Hacker News AI 2026
```

## 执行流程

### 1. 获取 X 内容

调用 `scripts/x_fetcher.py`：
```bash
python scripts/x_fetcher.py $GROK_API_KEY
```

### 2. 并行搜索热点

使用 WebSearch 搜索各方向热点。

### 3. 整理输出格式

```markdown
## 今日AI热点 - MMDD

---

### 🔥 X 热门
[从 Grok 获取的热门话题]

### 🐦 博主精选
[@username 的推文摘要]

### 🏢 模型厂商动态
...

### 🚀 新产品
...

### 🔬 研究动态
...

### 💬 社区热议
...
```

## 配置

### 环境变量

```bash
# Grok API Key（用于获取 X 内容）
export GROK_API_KEY="your-grok-api-key"
```

### 账号列表

编辑 `data/twitter_accounts.json` 添加更多 X 博主。

## 输出要求

- 每条热点必须有原文链接
- 包含热度数据
- 简洁明了
- 优先时效性强、有实操价值的内容
