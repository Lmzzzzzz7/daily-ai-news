---
name: daily-ai-news
description: 每日AI热点采集与推送。采集AI行业热点（包括X/Twitter），整理成结构化内容，支持发送到飞书群/私聊。触发方式：说"今日AI热点"或"每日AI新闻"。
---

# Daily AI News - 每日AI热点

## 触发
用户说"今日AI热点" → 执行采集 → 发送到飞书

---

## 流程（必须严格按顺序执行！）

### X 热门（必须用脚本！）
- **先进入目录**：`cd scripts/`
- **必须调用** `python3 x_fetcher.py` 获取 X 账号推文
- 用 Grok 中转获取推文正文
- 用 MiniMax 总结要点并排序
- **禁止用 WebSearch 代替！**
- 每条必须有：作者、原文链接、要点、热度

### WebSearch 并行搜索
- **每条必须有**：标题、作者/来源、原文链接、要点
- 并行搜索以下内容：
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

## 输出格式（严格按模板！）

```markdown
## 今日AI热点 - MMDD

---

### 🧑‍💻 AI博主实践分享

1. **[内容摘要]**
   - 作者：@用户名 / 博主名
   - 原文：[文章标题](https://具体URL)
   - 要点：一句话总结

2. **[内容摘要]**
   - 作者：@用户名
   - 原文：[文章标题](https://具体URL)
   - 要点：一句话总结

3. **[内容摘要]**
   - 作者：@用户名
   - 原文：[文章标题](https://具体URL)
   - 要点：一句话总结

---

### 🔥 X AI 热门

1. **[推文摘要]**
   - 作者：@用户名
   - 原文：[推文链接](https://x.com/xxx/status/xxx)
   - 要点：用一句话总结推文正文核心内容
   - 热度：⬆️ N likes | 🔄 N reposts

2. **[推文摘要]**
   - 作者：@用户名
   - 原文：[推文链接](https://x.com/xxx/status/xxx)
   - 要点：用一句话总结推文正文核心内容
   - 热度：⬆️ N likes | 🔄 N reposts

3. **[推文摘要]**
   - 作者：@用户名
   - 原文：[推文链接](https://x.com/xxx/status/xxx)
   - 要点：用一句话总结推文正文核心内容
   - 热度：⬆️ N likes | 🔄 N reposts

---

### 🚀 创业公司/新产品

1. **[产品名]** - 一句话描述
   - 原文：[Product Hunt](https://producthunt.com/posts/xxx)
   - 热度：⬆️ N upvotes

2. **[产品名]** - 一句话描述
   - 原文：[Product Hunt](https://producthunt.com/posts/xxx)
   - 热度：⬆️ N upvotes

3. **[产品名]** - 一句话描述
   - 原文：[Product Hunt](https://producthunt.com/posts/xxx)
   - 热度：⬆️ N upvotes

---

### 🏢 模型厂商动态

1. **[更新内容]**
   - 厂商：Anthropic / OpenAI / Google
   - 原文：[官方博客](https://具体URL)
   - 要点：关键变化

2. **[更新内容]**
   - 厂商：xxx
   - 原文：[链接](https://...)
   - 要点：xxx

3. **[更新内容]**
   - 厂商：xxx
   - 原文：[链接](https://...)
   - 要点：xxx

---

### 🤖 AI Agent工作流

1. **[标题]**
   - 原文：[链接](https://...)
   - 要点：xxx

2. **[标题]**
   - 原文：[链接](https://...)
   - 要点：xxx

3. **[标题]**
   - 原文：[链接](https://...)
   - 要点：xxx

---

### 🔬 AI研究/学术

1. **[论文/博客标题]**
   - 来源：DeepMind / Meta AI / arXiv
   - 原文：[链接](https://具体URL)
   - 要点：核心发现

2. **[论文/博客标题]**
   - 来源：xxx
   - 原文：[链接](https://...)
   - 要点：xxx

3. **[论文/博客标题]**
   - 来源：xxx
   - 原文：[链接](https://...)
   - 要点：xxx

---

### 💬 社区热议

1. **[讨论标题]**
   - 来源：r/ClaudeAI / Hacker News
   - 原文：[帖子链接](https://具体URL)
   - 热度：⬆️ upvotes | 💬 comments

2. **[讨论标题]**
   - 来源：xxx
   - 原文：[链接](https://...)
   - 热度：⬆️ xxx | 💬 xxx

3. **[讨论标题]**
   - 来源：xxx
   - 原文：[链接](https://...)
   - 热度：⬆️ xxx | 💬 xxx
```
