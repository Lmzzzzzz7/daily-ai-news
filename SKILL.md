---
name: daily-ai-news
description: 每日AI热点采集与推送。采集AI行业热点（包括X/Twitter），整理成结构化内容，支持发送到飞书群/私聊。触发方式：说"今日AI热点"或"每日AI新闻"。
---

# Daily AI News - 每日AI热点

## 触发
用户说"今日AI热点" → 执行采集 → 发送到飞书

---

## 数据来源

### 1. X (Twitter) - 通过 x_fetcher.py

使用 x_fetcher.py 脚本：
- 调用 `get_ai_posts_from_list()` 获取关注列表推文（每个博主最新1条）
- 用 Grok 获取每条推文正文
- 用 MiniMax 总结要点并质量排序

### 2. WebSearch 搜索（并行）

```
# 1. AI博主实践分享
Claude Code OR Cursor tips tricks workflow 2026

# 2. 创业公司/新产品
Product Hunt AI tools launch 2026

# 3. 模型厂商动态
Anthropic Claude OR OpenAI ChatGPT update 2026

# 4. AI Agent工作流
AI agent automation n8n workflow 2026

# 5. 社区讨论
Reddit ClaudeAI OR LocalLLaMA OR Hacker News AI 2026

# 6. 研究动态
AI research DeepMind OR Meta AI 2026
```

---

## 流程

### 第一步：获取 X 热门（3条）
- 读取 data/twitter_accounts.json 获取账号列表
- 用 Grok 搜索验证热度
- 超时则用 WebSearch 补充

### 第二步：WebSearch 并行搜索
6 个类别，每个 3 条

---

## 输出格式（严格按模板！）

```markdown
## 今日AI热点 - 0302

### 🧑‍💻 AI博主实践分享
1. **标题** - 原文：https://... - 要点：一句话

### 🔥 X AI 热门
### 🚀 创业公司/新产品
### 🏢 模型厂商动态
### 🤖 AI Agent工作流
### 🔬 AI研究/学术
### 💬 社区热议
```

## 规则
- ❌ 禁止：开场白、总结、过渡句
- ✅ 必须：7 分类 × 3 条，每条有链接
