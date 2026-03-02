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

## 输出格式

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

## 输出要求

- **AI博主实践分享**：来自WebSearch，优先实操类教程、工作流分享
- **X AI 热门**：来自关注列表推文，Grok 获取正文，MiniMax 总结要点 + 质量排序，取前三
- **每条热点必须有原文链接**：不是主域名，而是具体文章/帖子URL
- 按6个分类整理：博主分享、X热门、厂商动态、新产品、研究、社区
- 优先有实操价值的内容
- 必须用中文
- 总共约 17-20 条内容

---

## 执行流程（重要！）

### 第一步：获取 X 热门（必须！）

1. 读取 `data/twitter_accounts.json` 获取关注账号列表
2. 对每个账号调用 `get_account_recent_ai_posts(username)` 获取最新 AI 相关推文
3. 用 Grok 搜索验证热度，筛选出最热的 3 条
4. 整理到"🔥 X AI 热门"分类

### 第二步：WebSearch 并行搜索（6个类别）

并行搜索以下内容，整理到对应分类：
1. AI博主实践分享
2. 创业公司/新产品
3. 模型厂商动态
4. AI Agent工作流
5. 社区讨论
6. AI研究/学术

### 第三步：汇总输出

按格式模板整理成最终内容，发送到飞书
