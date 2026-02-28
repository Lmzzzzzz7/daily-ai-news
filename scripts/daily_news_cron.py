#!/usr/bin/env python3
"""
每日 AI 热点采集 - 严格按照 SKILL.md 格式输出
支持 Grok 和 OpenRouter 两种 API
"""

import os
import sys
import requests
from datetime import datetime
import subprocess

# ========== 配置 ==========
# 选择 API 方式: "grok" 或 "openrouter"
API_PROVIDER = os.environ.get("API_PROVIDER", "grok")

# Grok 中转 API 配置
GROK_API_KEY = os.environ.get("GROK_API_KEY", "sk-vcQq5AjC8WdGxD84GUcmVwMDIRFkzUJvKCgonU17YUY5I06A")
GROK_API_BASE = os.environ.get("GROK_API_BASE", "https://api.kr777.top/v1")

# OpenRouter 配置
OPENROUTER_API_KEY = os.environ.get("OPENROUTER_API_KEY", "")
OPENROUTER_MODEL = os.environ.get("OPENROUTER_MODEL", "openai/gpt-4o")


# 【直接引用 SKILL.md 的格式要求】
SKILL_FORMAT = """
## 输出格式（来自 SKILL.md）

```markdown
## 今日AI热点 - MMDD

---

### 🔥 X AI 热门

1. **[推文摘要]**
   - 作者：@用户名
   - 原文：[推文链接](https://x.com/xxx/status/xxx)
   - 热度：⬆️ N likes | 🔄 N reposts

2. **[推文摘要]**
   - 作者：@用户名
   - 原文：[推文链接](https://x.com/xxx/status/xxx)
   - 热度：⬆️ N likes | 🔄 N reposts

3. **[推文摘要]**
   - 作者：@用户名
   - 原文：[推文链接](https://x.com/xxx/status/xxx)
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
```

## 输出要求（来自 SKILL.md）

- **X AI 热门**：必须来自 x.com（具体推文链接），有作者和热度数据
- **每条热点必须有原文链接**：不是主域名，而是具体文章/帖子URL
- 按5个分类整理：X热门、厂商动态、新产品、研究、社区
- 必须用中文
- 总共约 14-17 条内容
"""


def call_grok(prompt: str) -> str:
    """调用 Grok API"""
    url = f"{GROK_API_BASE}/chat/completions"
    headers = {
        "Authorization": f"Bearer {GROK_API_KEY}",
        "Content-Type": "application/json"
    }
    data = {
        "model": "grok-3",
        "messages": [{"role": "user", "content": prompt}],
        "max_tokens": 4000,
        "web_search": True
    }
    
    try:
        response = requests.post(url, headers=headers, json=data, timeout=180)
        response.raise_for_status()
        result = response.json()
        return result["choices"][0]["message"]["content"]
    except Exception as e:
        return f"错误: {str(e)}"


def call_openrouter(prompt: str) -> str:
    """调用 OpenRouter API"""
    url = "https://openrouter.ai/api/v1/chat/completions"
    headers = {
        "Authorization": f"Bearer {OPENROUTER_API_KEY}",
        "Content-Type": "application/json",
        "HTTP-Referer": "https://github.com/Lmzzzzzz7/daily-ai-news",
        "X-Title": "Daily AI News"
    }
    data = {
        "model": OPENROUTER_MODEL,
        "messages": [{"role": "user", "content": prompt}],
        "max_tokens": 4000
    }
    
    try:
        response = requests.post(url, headers=headers, json=data, timeout=180)
        response.raise_for_status()
        result = response.json()
        return result["choices"][0]["message"]["content"]
    except Exception as e:
        return f"错误: {str(e)}"


def call_api(prompt: str) -> str:
    """统一 API 调用入口"""
    if API_PROVIDER == "openrouter":
        return call_openrouter(prompt)
    else:
        return call_grok(prompt)


def generate_news() -> str:
    """生成 AI 新闻 - 完全按照 SKILL.md 格式"""
    
    date_str = datetime.now().strftime('%m%d')
    
    prompt = f"""请生成今日AI热点，必须严格按照以下 SKILL.md 格式输出：

{SKILL_FORMAT}

请严格按照上面的格式模板输出，每条内容都必须有具体 URL 链接（不是主域名）。
日期填写今天的：{date_str}
总共约 14-17 条内容。
必须用中文。"""
    
    print(f"[1/1] 生成 AI 热点（使用 {API_PROVIDER}）...")
    news = call_api(prompt)
    print(f"  -> 完成 (长度: {len(news)})")
    
    return news


def send_to_feishu(message: str):
    """发送到飞书"""
    cmd = [
        "openclaw", "message", "send",
        "--channel", "feishu",
        "--target", "ou_cf452ca95511082befb418fc09b5118f",
    ]
    
    max_len = 8000
    if len(message) <= max_len:
        subprocess.run(cmd + ["--message", message], timeout=30)
    else:
        parts = [message[i:i+max_len] for i in range(0, len(message), max_len)]
        for i, part in enumerate(parts):
            subprocess.run(cmd + ["--message", f"[{i+1}/{len(parts)}]\n\n{part}"], timeout=30)


def main():
    print(f"=== 每日AI热点采集 {datetime.now().strftime('%Y-%m-%d %H:%M:%S')} ===")
    print(f"API: {API_PROVIDER}")
    
    # 生成新闻
    news = generate_news()
    
    # 保存到文件
    output_file = "/root/.openclaw/workspace/daily-ai-news/output.md"
    with open(output_file, "w", encoding="utf-8") as f:
        f.write(news)
    
    # 发送到飞书
    print(f"\n[发送] 发送到飞书...")
    send_to_feishu(news)
    print("完成!")


if __name__ == "__main__":
    # 支持命令行参数覆盖配置
    if len(sys.argv) > 1:
        API_PROVIDER = sys.argv[1]
    if len(sys.argv) > 2:
        if API_PROVIDER == "grok":
            GROK_API_KEY = sys.argv[2]
        else:
            OPENROUTER_API_KEY = sys.argv[2]
    
    main()
