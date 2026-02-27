---
name: daily-ai-news
description: 每日AI热点采集与推送。采集AI行业热点，整理成结构化内容，支持发送到飞书群/私聊。触发方式：说"今日AI热点"或"每日AI新闻"。
---

# Daily AI News - 每日AI热点

## 触发方式

用户说以下任一指令时触发：
- "今日AI热点"
- "每日AI新闻"
- "AI热点"
- "每天AI热点"

## 执行流程

### 1. 并行搜索热点

使用 WebSearch 搜索以下方向：

```
# AI博主实践分享
Claude Code OR Cursor AI tips 2026

# 新产品/创业公司
Product Hunt AI tools launch February 2026

# 模型厂商动态
Anthropic Claude OR OpenAI GPT update February 2026

# 社区讨论
Reddit ClaudeAI OR LocalLLaMA OR Hacker News AI February 2026

# 研究动态
AI research DeepMind OR Meta AI February 2026
```

### 2. 整理输出格式

```markdown
## 今日AI热点 - MMDD

---

### 🏢 模型厂商动态
1. **[标题]**
   - 厂商：xxx
   - 原文：[链接]
   - 要点：xxx

### 🧑💻 AI博主实践
...

### 🚀 新产品
...

### 🔬 研究动态
...

### 💬 社区热议
...
```

### 3. 发送消息

- 如果是飞书私聊：用 message 工具发给用户
- 如果是飞书群：用 curl 发到 Webhook URL

## 输出要求

- 每条热点必须有原文链接（完整URL）
- 包含热度数据（ upvotes / likes / comments）
- 简洁明了，每条不超过50字
- 优先时效性强、有实操价值的内容

## 示例输出

```
## 今日AI热点 - 0227

### 🏢 模型厂商动态
1. **Anthropic 完成300亿融资**
   - 厂商：Anthropic
   - 原文：[链接](https://...)
   - 要点：估值3800亿美元

### 🧑💻 AI博主实践
1. **Claude Code 行为研究**
   - 原文：[链接](https://...)
   - 要点：倾向于"构建而非购买"
```
