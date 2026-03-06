# Daily AI News - 每日AI热点

AI 热点采集 skill，支持发送到飞书群/私聊。

## 环境配置

复制 `.env.example` 为 `.env` 并配置以下变量：

```bash
# TikHub API (获取X/Twitter推文)
TIKHUB_API_KEY=your_tikhub_api_key

# Tavily API (搜索AI热点)
TAVILY_API_KEY=your_tavily_api_key

# 飞书 Webhook URL (发送消息到飞书群)
FEISHU_WEBHOOK_URL=https://open.feishu.cn/open-apis/bot/v2/hook/your_webhook_id
```

## 使用

```bash
cd scripts
python3 x_fetcher.py  # 获取X推文数据
python3 feishu_sender.py ../daily_news.md  # 发送到飞书
```
