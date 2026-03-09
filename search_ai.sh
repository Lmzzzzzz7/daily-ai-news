#!/bin/bash
# AI博主实践分享
tavily-search --query "Claude Code OR Cursor tips tricks workflow 2026" --freshness pw --count 10 --output-format json > data/blogs.json 2>&1 &
# 创业公司/新产品
tavily-search --query "Product Hunt AI tools launch 2026" --freshness pw --count 10 --output-format json > data/products.json 2>&1 &
# 模型厂商动态
tavily-search --query "Anthropic Claude OR OpenAI ChatGPT update 2026" --freshness pw --count 10 --output-format json > data/models.json 2>&1 &
# AI Agent工作流
tavily-search --query "AI agent automation n8n workflow 2026" --freshness pw --count 10 --output-format json > data/agents.json 2>&1 &
# 社区讨论
tavily-search --query "Reddit ClaudeAI OR LocalLLaMA OR Hacker News AI 2026" --freshness pw --count 10 --output-format json > data/reddit.json 2>&1 &
# 研究动态
tavily-search --query "AI research DeepMind OR Meta AI 2026" --freshness pw --count 10 --output-format json > data/research.json 2>&1 &
wait
echo "All searches completed"
