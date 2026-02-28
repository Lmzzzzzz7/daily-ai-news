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

使用 x_fetcher.py 脚本调用 Grok API：
- **必须使用 `get_ai_posts_from_list()` 函数**获取关注列表推文
- 从 `data/twitter_accounts.json` 读取关注列表

**X AI 热门筛选流程（在 x_fetcher.py 中实现）：**
1. 调用 `get_ai_posts_from_list()` 获取所有博主的推文
2. 用 Grok 获取每条推文的**正文**
3. 用 Grok 总结每条推文的**要点**（1句话）
4. 用 MiniMax 对所有要点进行**质量排序**：
   - ✅ 优质：含具体产品/技术/数据/行业动态
   - ❌ 低质：纯情绪/ meme/无关内容
5. 取**质量最高的前3条**展示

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

## 输出格式

```markdown
## 今日AI热点 - MMDD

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

### 🚀 创业公司/新产品

1. **[产品名]** - 一句话描述
   - 原文：[Product Hunt](https://producthunt.com/posts/xxx)
   - 热度：⬆️ N upvotes

2. **[产品名]** - 一句话描述
   - 原文：[链接](https://...)
   - 热度：⬆️ N upvotes

3. **[产品名]** - 一句话描述
   - 原文：[链接](https://...)
   - 热度：⬆️ N upvotes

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

- **X AI 热门**：必须来自关注列表，用 get_ai_posts_from_list() 获取，按要点质量排序取前三
- **每条热点必须有原文链接**：不是主域名，而是具体文章/帖子URL
- 按5个分类整理：X热门、厂商动态、新产品、研究、社区
- 必须用中文
- 总共约 14-17 条内容
