---
name: daily-ai-news
description: 每日AI热点采集与推送。采集AI行业热点（包括X/Twitter），整理成结构化内容，支持发送到飞书群/私聊。触发方式：说"今日AI热点"或"每日AI新闻"。
---

# Daily AI News - 每日AI热点

## 触发指令

- 今日AI热点
- 每日AI新闻
- AI热点
- 每天AI热点

## 执行流程

### 步骤1：获取X推文
```bash
cd skills/daily-ai-news/scripts && python3 x_fetcher.py
```

### 步骤2：生成日报
用 Tavily 搜索 AI 热点，按输出格式生成 7 个分类各 5 条内容（共 35 条），保存到 `daily_news.md`

### 步骤3：发送
```bash
cd skills/daily-ai-news/scripts && python3 feishu_sender.py ../../daily_news.md
```

## 数据来源

### 时间范围
只采集**最近 3 天**的内容，旧内容一律丢弃。

### 1. X (Twitter) → "X AI 热门"

运行脚本获取：`python3 x_fetcher.py`

**【强制要求】X AI 热门必须使用 x_fetcher.py 输出的 JSON 数据中的推文，禁止从任何其他来源（如 Tavily、HN、The Verge 等）补充内容。**

如果 x_fetcher.py 返回的推文不足 5 条，**只能从该 JSON 数据中筛选更优质的推文**，而不是补充其他来源。

**智能筛选**：获取推文后，用 LLM 从所有推文中筛选并**按 AI 相关性排序**，选出最相关的前 5 条。筛选标准：
- 与 AI/大模型/技术强相关
- 有新闻价值/观点/技术细节
- 过滤低质量内容（转发、纯媒体、广告、闲聊等）

### 2. Tavily 搜索 → 其他 6 个分类

```
# 1. AI博主实践分享
Claude Code OR Cursor tips tricks workflow 2026

# 2. 创业公司/新产品
Product Hunt AI tools launch 2026

# 3. 模型厂商动态
Anthropic Claude OR OpenAI ChatGPT update 2026

# 4. AI研究/学术
AI research DeepMind OR Meta AI breakthrough 2026

# 5. Reddit AI 热门
site:reddit.com

# 6. 社区热议
Hacker News AI OR Reddit AI discussion 2026
```

## 硬性要求

- 7 个分类，每分类 5 条，共 **35 条**
- 每条必须有：标题、原文链接、要点
- **每个分类必须保证 5 条，宁可重复也不可少于 5 条**

## 输出格式

```markdown
## 今日AI热点 - MMDD

---

### 🔥 X AI 热门

1. **[推文摘要]**
   - 作者：@用户名
   - 原文：[推文链接](https://x.com/xxx/status/xxx)
   - 要点：一句话总结核心内容
   - 热度：⬆️ N likes | 🔄 N reposts

2. **[推文摘要]**
   ...

5条

---

### 🧑‍💻 AI博主实践分享

1. **[内容摘要]**
   - 作者：@用户名 / 博主名
   - 原文：[文章标题](https://具体URL)
   - 要点：一句话总结

5条

---

### 🚀 创业公司/新产品

1. **[产品名]** - 一句话描述
   - 原文：[Product Hunt](https://producthunt.com/posts/xxx)
   - 热度：⬆️ N upvotes

5条

---

### 🏢 模型厂商动态

1. **[更新内容]**
   - 厂商：Anthropic / OpenAI / Google
   - 原文：[官方博客](https://具体URL)
   - 要点：关键变化

5条

---

### 🔬 AI研究/学术

1. **[论文/博客标题]**
   - 来源：DeepMind / Meta AI / arXiv
   - 原文：[链接](https://具体URL)
   - 要点：核心发现

5条

---

### 🔥 Reddit AI 热门

**注意：链接必须是真实的 reddit.com 帖子链接，禁止伪造**

1. **[帖子摘要]**
   - 社区：r/xxx
   - 原文：[帖子链接](https://www.reddit.com/r/xxx/comments/xxx/)
   - 要点：一句话总结
   - 热度：⬆️ N upvotes | 💬 N comments

5条

---

### 💬 社区热议

1. **[讨论标题]**
   - 来源：r/ClaudeAI / Hacker News
   - 原文：[帖子链接](https://具体URL)
   - 热度：⬆️ N upvotes | 💬 N comments

5条
```
