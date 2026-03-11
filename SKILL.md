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

### 2. Tavily 搜索 → 其他 6 个分类

搜索信源：

| 分类 | 搜索关键词 |
|-----|-----------|
| AI博主实践分享 | Claude Code OR Cursor tips tricks workflow 2026 |
| 创业公司/新产品 | Product Hunt AI tools launch 2026 |
| 模型厂商动态 | Anthropic Claude OR OpenAI ChatGPT update 2026 |
| AI研究/学术 | AI research DeepMind OR Meta AI breakthrough 2026 |
| Reddit AI 热门 | site:reddit.com |
| 社区热议 | Hacker News AI OR Reddit AI discussion 2026 |

---

## X AI 热门 - 智能过滤

### 过滤规则

获取推文后，用 LLM 严格过滤以下低质量内容：

| 类型 | 说明 |
|-----|------|
| 🚫 转发 | 含 "RT @" 或明显转发 |
| 📷 纯媒体 | 图片/链接无文字，或 <50 字符 |
| 📢 广告 | 推广、付费、邀请链接 |
| 💬 闲聊 | "聊得很好"、"期待交流" 等 |
| ❓ 提问/投票 | "你怎么看"、"选A还是B" |
| 📢 声明 | 简单状态更新无详情 |

### 质量标准

保留的推文必须满足**至少一项**：

- 📰 **新闻**：有具体事实、数据、事件
- 💡 **观点**：有独特看法、分析、预测
- 🛠️ **技术**：代码、工具、技巧有细节
- 📦 **产品**：功能、定价、发布日期
- 🔬 **研究**：论文、实验、数据

### 示例

**应过滤：**
- ❌ "与Andrew聊得很好，期待再次交流"
- ❌ "PolyMRR是一个非常酷的指标"
- ❌ "投票：你更喜欢A还是B？"

**应保留：**
- ✅ "ChatGPT上线交互式可视化，含滑块、实时图表..."
- ✅ "Yann LeCun：关于XXX的正确答案，超过45亿美元"

> 过滤后不足 5 条时，宁缺毋滥，最多保留 5 条。

---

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

2. ...
（5 条）

---

### 🧑‍💻 AI博主实践分享

1. **[内容摘要]**
   - 作者：@用户名 / 博主名
   - 原文：[文章标题](https://具体URL)
   - 要点：一句话总结
   - 热度：⬆️ N upvotes

2. ...
（5 条）

---

### 🚀 创业公司/新产品

1. **[产品名]** - 一句话描述
   - 原文：[Product Hunt](https://producthunt.com/posts/xxx)
   - 热度：⬆️ N upvotes

2. ...
（5 条）

---

### 🏢 模型厂商动态

1. **[更新内容]**
   - 厂商：Anthropic / OpenAI / Google
   - 原文：[官方博客](https://具体URL)
   - 要点：关键变化

2. ...
（5 条）

---

### 🔬 AI研究/学术

1. **[论文/博客标题]**
   - 来源：DeepMind / Meta AI / arXiv
   - 原文：[链接](https://具体URL)
   - 要点：核心发现

2. ...
（5 条）

---

### 🔥 Reddit AI 热门

> 链接必须是真实的 reddit.com 帖子，禁止伪造

1. **[帖子摘要]**
   - 社区：r/xxx
   - 原文：[帖子链接](https://www.reddit.com/r/xxx/comments/xxx/)
   - 要点：一句话总结
   - 热度：⬆️ N upvotes | 💬 N comments

2. ...
（5 条）

---

### 💬 社区热议

1. **[讨论标题]**
   - 来源：r/ClaudeAI / Hacker News
   - 原文：[帖子链接](https://具体URL)
   - 热度：⬆️ N upvotes | 💬 N comments

2. ...
（5 条）

---

## 硬性要求

- 7 个分类，每分类 5 条，共 **35 条**
- 每条必须有：标题、原文链接、要点
- **每个分类必须保证 5 条，宁可重复也不可少于 5 条**
