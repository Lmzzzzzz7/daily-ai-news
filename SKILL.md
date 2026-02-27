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
- 获取 X 上 AI 相关热门推文
- 从关注列表获取博主最近发的 AI 相关推文
- 使用 x_fetcher.py 脚本

### 2. WebSearch 搜索（并行）
```
# 模型厂商动态
Anthropic Claude OR OpenAI GPT update 2026

# 新产品/创业公司
Product Hunt AI tools launch 2026

# 社区讨论
Reddit ClaudeAI OR LocalLLaMA OR Hacker News AI 2026

# 研究动态
AI research DeepMind OR Meta AI 2026
```

## 执行流程

### 第一步：获取 X 内容
使用 x_fetcher.py 调用 Grok API 获取：
- X AI 热门推文

### 第二步：并行 WebSearch 搜索
- 模型厂商动态
- 新产品/创业公司
- 社区讨论
- 研究动态

### 第三步：整理输出

```
## 今日AI热点 - MMDD

---

### 🔥 X AI 热门
从Grok获取的X热门推文，必须有x.com链接

### 🏢 模型厂商动态
...

### 🚀 新产品/创业公司
...

### 🔬 AI研究/学术
...

### 💬 社区热议
...
```

## 输出要求

| 分类 | 数量 |
|------|------|
| X AI 热门 | 3条，必须有x.com链接 |
| 模型厂商动态 | 3条 |
| 新产品 | 3条 |
| 研究动态 | 2条 |
| 社区热议 | 3条 |

- 每条必须有原文链接（完整URL）
- 必须用中文
