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

## 执行流程

当触发时，按以下步骤执行：

### 步骤1：获取X推文数据
```bash
cd skills/daily-ai-news/scripts && python3 x_fetcher.py
```

### 步骤2：生成完整日报
用 tavily 搜索 AI 热点，按照 SKILL.md 中的输出格式生成 7 个分类每个 5 条的内容（共 35 条），保存到 `daily_news.md`

### 步骤3：发送
```bash
cd skills/daily-ai-news/scripts && python3 feishu_sender.py ../../daily_news.md
```

## 数据来源

### 时间筛选：只采集最近 3 天的内容

### 1. X (Twitter) - 仅用于 "X AI 热门" 分类

**必须运行脚本**：`cd scripts/ && python3 x_fetcher.py`

生成的文件 `data/x_tweets.json` 包含所有博主的最新推文，**仅用于 "X AI 热门" 分类**。

### 2. WebSearch 搜索 - 用于其他 6 个分类

使用 Tavily API 进行搜索，**所有搜索查询必须添加时间限制：within last 3 days**

**禁止用 Grok 的 web_search 功能！**

```
# 1. AI博主实践分享 (Tavily)
Claude Code OR Cursor tips tricks workflow 2026 within:last:3d

# 2. 创业公司/新产品 (Tavily)
Product Hunt AI tools launch 2026 within:last:3d

# 3. 模型厂商动态 (Tavily)
Anthropic Claude OR OpenAI ChatGPT update 2026 within:last:3d

# 4. AI研究/学术 (Tavily)
AI research DeepMind OR Meta AI breakthrough 2026 within:last:3d

# 5. X AI 热门 - 用 x_fetcher.py 结果，不要用 Tavily

# 6. Reddit AI 热门 (Tavily)
Reddit ClaudeAI OR LocalLLaMA OR ChatGPT 2026 within:last:3d

# 7. 社区热议 (Tavily)
Hacker News AI OR Reddit AI discussion 2026 within:last:3d
```

**重要提醒：**
- "X AI 热门" 分类必须使用 x_fetcher.py 获取的数据，不要用 Tavily 搜索
- 其他 6 个分类使用 Tavily 搜索结果
- 所有 Tavily 搜索必须带时间筛选 `within:last:3d`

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

4. **[内容摘要]**
   - 作者：@用户名
   - 原文：[文章标题](https://具体URL)
   - 要点：一句话总结

5. **[内容摘要]**
   - 作者：@用户名
   - 原文：[文章标题](https://具体URL)
   - 要点：一句话总结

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

4. **[产品名]** - 一句话描述
   - 原文：[Product Hunt](https://producthunt.com/posts/xxx)
   - 热度：⬆️ N upvotes

5. **[产品名]** - 一句话描述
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

4. **[更新内容]**
   - 厂商：xxx
   - 原文：[链接](https://...)
   - 要点：xxx

5. **[更新内容]**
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

4. **[论文/博客标题]**
   - 来源：xxx
   - 原文：[链接](https://...)
   - 要点：xxx

5. **[论文/博客标题]**
   - 来源：xxx
   - 原文：[链接](https://...)
   - 要点：xxx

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

4. **[推文摘要]**
   - 作者：@用户名
   - 原文：[推文链接](https://x.com/xxx/status/xxx)
   - 要点：用一句话总结推文正文核心内容
   - 热度：⬆️ N likes | 🔄 N reposts

5. **[推文摘要]**
   - 作者：@用户名
   - 原文：[推文链接](https://x.com/xxx/status/xxx)
   - 要点：用一句话总结推文正文核心内容
   - 热度：⬆️ N likes | 🔄 N reposts

---

### 🔥 Reddit AI 热门

1. **[帖子摘要]**
   - 社区：r/ClaudeAI / r/LocalLLaMA / r/ChatGPT
   - 原文：[帖子链接](https://reddit.com/...))
   - 要点：用一句话总结帖子核心内容
   - 热度：⬆️ upvotes | 💬 comments

2. **[帖子摘要]**
   - 社区：xxx
   - 原文：[链接](https://...)
   - 要点：xxx
   - 热度：⬆️ xxx | 💬 xxx

3. **[帖子摘要]**
   - 社区：xxx
   - 原文：[链接](https://...)
   - 要点：xxx
   - 热度：⬆️ xxx | 💬 xxx

4. **[帖子摘要]**
   - 社区：xxx
   - 原文：[链接](https://...)
   - 要点：xxx
   - 热度：⬆️ xxx | 💬 xxx

5. **[帖子摘要]**
   - 社区：xxx
   - 原文：[链接](https://...)
   - 要点：xxx
   - 热度：⬆️ xxx | 💬 xxx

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

4. **[讨论标题]**
   - 来源：xxx
   - 原文：[链接](https://...)
   - 热度：⬆️ xxx | 💬 xxx

5. **[讨论标题]**
   - 来源：xxx
   - 原文：[链接](https://...)
   - 热度：⬆️ xxx | 💬 xxx

```


**必须按照输出格式和数据来源要求执行！**

- 7 个分类，每分类 5 条，共 35 条
- 每条必须有：标题、原文链接、要点
