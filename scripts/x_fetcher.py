#!/usr/bin/env python3
"""
X (Twitter) 内容获取模块
使用 Grok API 或 OpenRouter 获取指定博主的 AI 相关推文
"""

import os
import json
import requests
from datetime import datetime, timedelta

# ========== 加载 .env 配置 ==========
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
SKILL_DIR = os.path.dirname(SCRIPT_DIR)
ENV_FILE = os.path.join(SKILL_DIR, ".env")

def load_env():
    """从 .env 文件加载配置"""
    if os.path.exists(ENV_FILE):
        with open(ENV_FILE, "r") as f:
            for line in f:
                line = line.strip()
                if line and not line.startswith("#") and "=" in line:
                    key, value = line.split("=", 1)
                    os.environ.setdefault(key.strip(), value.strip())

load_env()

# TikHub API 配置 (优先级最高)
TIKHUB_API_KEY = os.environ.get("TIKHUB_API_KEY", "")
TIKHUB_API_BASE = os.environ.get("TIKHUB_API_BASE", "https://api.tikhub.io/api/v1/twitter/web")

# ========== 配置 ==========
# 选择 API 方式: "tikhub", "grok" 或 "openrouter"
API_PROVIDER = os.environ.get("API_PROVIDER", "tikhub")

# Grok 中转 API 配置
GROK_API_BASE = os.environ.get("GROK_API_BASE", "https://api.kr777.top/v1")
GROK_API_KEY = os.environ.get("GROK_API_KEY", "")

# OpenRouter 配置
OPENROUTER_API_KEY = os.environ.get("OPENROUTER_API_KEY", "")
OPENROUTER_MODEL = os.environ.get("OPENROUTER_MODEL", "openai/gpt-4o")


# ========== TikHub API 调用 ==========

def call_tikhub_twitter_search(query: str, search_type: str = "Top", limit: int = 10) -> dict:
    """使用 TikHub API 搜索 Twitter 推文"""
    url = f"{TIKHUB_API_BASE}/fetch_search_timeline"
    headers = {
        "Authorization": f"Bearer {TIKHUB_API_KEY}",
    }
    params = {
        "keyword": query,
        "search_type": search_type
    }
    
    try:
        response = requests.get(url, headers=headers, params=params, timeout=30)
        response.raise_for_status()
        return response.json()
    except Exception as e:
        return {"error": str(e)}


def call_tikhub_user_tweets(username: str, cursor: str = None, limit: int = 20) -> dict:
    """使用 TikHub API 获取用户推文"""
    url = f"{TIKHUB_API_BASE}/fetch_user_post_tweet"
    headers = {
        "Authorization": f"Bearer {TIKHUB_API_KEY}",
    }
    params = {
        "screen_name": username
    }
    if cursor:
        params["cursor"] = cursor
    
    try:
        response = requests.get(url, headers=headers, params=params, timeout=30)
        response.raise_for_status()
        return response.json()
    except Exception as e:
        return {"error": str(e)}


def call_tikhub_trending() -> dict:
    """使用 TikHub API 获取趋势推文"""
    url = f"{TIKHUB_API_BASE}/fetch_trending"
    headers = {
        "Authorization": f"Bearer {TIKHUB_API_KEY}",
    }
    
    try:
        response = requests.get(url, headers=headers, timeout=30)
        response.raise_for_status()
        return response.json()
    except Exception as e:
        return {"error": str(e)}


def parse_tikhub_tweets(tikhub_data: dict, filter_retweets: bool = False, min_length: int = 200) -> list:
    """解析 TikHub API 返回的推文数据
    
    Args:
        tikhub_data: TikHub API 返回的数据
        filter_retweets: 是否过滤掉转发推文（默认True）
        min_length: 推文最短长度要求（默认200字符），低于此长度的会被过滤
    """
    tweets = []
    
    if "error" in tikhub_data:
        return [{"error": tikhub_data["error"]}]
    
    # TikHub 返回格式：data -> timeline (array)
    try:
        data = tikhub_data.get("data", {})
        
        # 检查是否有错误
        if data.get("error"):
            return [{"error": data.get("error")}]
        
        # 获取 timeline 列表
        timeline = data.get("timeline", [])
        
        for item in timeline:
            tweet_text = item.get("text", "")
            
            # 过滤转发推文（RT @ 开头或包含 RT @）
            if filter_retweets:
                if tweet_text.startswith("RT @") or tweet_text.startswith("RT "):
                    continue
            
            # 过滤太短的推文
            if len(tweet_text.strip()) < min_length:
                continue
            
            tweets.append({
                "id": item.get("tweet_id", ""),
                "text": tweet_text,
                "username": item.get("author", {}).get("screen_name", ""),
                "user_display_name": item.get("author", {}).get("name", ""),
                "created_at": item.get("created_at", ""),
                "likes": item.get("favorites", 0),
                "retweets": item.get("retweets", 0),
                "replies": item.get("replies", 0),
                "url": f"https://x.com/{item.get('author', {}).get('screen_name', '')}/status/{item.get('tweet_id', '')}"
            })
        
    except Exception as e:
        return [{"error": f"Parse error: {str(e)}"}]
    
    return tweets

# ========== 从 JSON 文件读取 X 账号列表 ==========
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_FILE = os.path.join(os.path.dirname(SCRIPT_DIR), "data", "twitter_accounts.json")

def load_twitter_accounts() -> list:
    """从 JSON 文件加载 X 账号列表"""
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except Exception as e:
        print(f"警告: 无法加载账号列表: {e}")
        return []

TWITTER_ACCOUNTS = load_twitter_accounts()


# ========== API 调用 ==========

def call_grok(prompt: str) -> str:
    """调用 Grok API"""
    global GROK_API_KEY
    
    if not GROK_API_KEY:
        return "Error: GROK_API_KEY not set"
    
    url = f"{GROK_API_BASE}/chat/completions"
    headers = {
        "Authorization": f"Bearer {GROK_API_KEY}",
        "Content-Type": "application/json"
    }
    data = {
        "model": "x-ai/grok-3",
        "messages": [{"role": "user", "content": prompt}],
        "max_tokens": 2000,
        "web_search": True
    }
    
    try:
        response = requests.post(url, headers=headers, json=data, timeout=120)
        response.raise_for_status()
        result = response.json()
        return result["choices"][0]["message"]["content"]
    except Exception as e:
        return f"Error: {str(e)}"


def call_openrouter(prompt: str) -> str:
    """调用 OpenRouter API"""
    global OPENROUTER_API_KEY, OPENROUTER_MODEL
    
    if not OPENROUTER_API_KEY:
        return "Error: OPENROUTER_API_KEY not set"
    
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
        "max_tokens": 2000
    }
    
    try:
        response = requests.post(url, headers=headers, json=data, timeout=120)
        response.raise_for_status()
        result = response.json()
        return result["choices"][0]["message"]["content"]
    except Exception as e:
        return f"Error: {str(e)}"


def call_api(prompt: str) -> str:
    """统一 API 调用入口"""
    if API_PROVIDER == "openrouter":
        return call_openrouter(prompt)
    elif API_PROVIDER == "tikhub":
        return "TikHub 模式：请使用专门的 TikHub 函数获取推文"
    else:
        return call_grok(prompt)


# ========== TikHub 专用函数 ==========

def get_x_trending_topics() -> str:
    """获取 X 上当前的 AI 热门推文 (TikHub优先)"""
    if API_PROVIDER == "tikhub":
        # 使用 TikHub 搜索 AI 相关趋势推文
        result = call_tikhub_twitter_search("AI artificial intelligence", limit=20)
        tweets = parse_tikhub_tweets(result, filter_retweets=True)
        
        if not tweets or "error" in tweets[0]:
            return f"Error: {tweets[0].get('error', 'No tweets found')}"
        
        # 格式化输出
        output = "🔥 X AI 热门推文\n\n"
        for i, tweet in enumerate(tweets[:10], 1):
            output += f"{i}. {tweet['text'][:200]}...\n"
            output += f"   作者: @{tweet['username']}\n"
            output += f">   热度: ❤️ {tweet['likes']} | 🔄 {tweet['retweets']}\n"
            output += f"   链接: {tweet['url']}\n\n"
        
        return output
    else:
        # 使用 Grok/OpenRouter
        prompt = """请从 X (Twitter) 获取当前最热门的 AI 相关推文。

【输出格式 - 必须严格遵守】：
每条必须包含：
1. 推文完整摘要
2. 完整的 x.com 链接（格式：https://x.com/用户名/status/数字）

请提供3条最热门的AI相关推文，必须有完整x.com链接！请用中文。"""
        return call_api(prompt)


def get_account_recent_ai_posts(username: str, days: int = 3) -> str:
    """获取指定账号近期的 AI 相关推文 (TikHub优先)"""
    if API_PROVIDER == "tikhub":
        result = call_tikhub_user_tweets(username, limit=50)
        tweets = parse_tikhub_tweets(result, filter_retweets=True)
        
        if not tweets or "error" in tweets[0]:
            return f"Error: {tweets[0].get('error', f'No tweets found for @{username}')}"
        
        # 过滤近期的推文
        from datetime import datetime, timedelta
        cutoff = datetime.now() - timedelta(days=days)
        
        recent_tweets = []
        for tweet in tweets:
            try:
                tweet_date = datetime.strptime(tweet['created_at'], '%a %b %d %H:%M:%S %z %Y')
                if tweet_date.replace(tzinfo=None) >= cutoff:
                    recent_tweets.append(tweet)
            except:
                recent_tweets.append(tweet)  # 保留无法解析日期的推文
        
        if not recent_tweets:
            return f"@{username} 近 {days} 天没有推文"
        
        # 格式化输出
        output = f"@{username} 近期推文 ({len(recent_tweets)} 条):\n\n"
        for tweet in recent_tweets[:10]:
            output += f"• {tweet['text'][:150]}...\n"
            output += f"   热度: ❤️ {tweet['likes']} | 🔄 {tweet['retweets']}\n"
            output += f"   {tweet['url']}\n\n"
        
        return output
    else:
        prompt = f"""请搜索 X (Twitter) 上 @{username} 最近 {days} 天内发布的与 AI 相关的推文。

【必须输出该博主发的与AI相关的具体推文】
每条包含：
1. 推文摘要
2. 推文链接（必须是 x.com/status/xxx 格式）
3. 互动数据

如果没有AI相关推文，请说明。请用中文回复。"""
        return call_api(prompt)


# ========== 功能函数 ==========

def get_x_trending_topics() -> str:
    """获取 X 上当前的 AI 热门推文"""
    prompt = """请从 X (Twitter) 获取当前最热门的 AI 相关推文。

【输出格式 - 必须严格遵守】：
每条必须包含：
1. 推文完整摘要
2. 完整的 x.com 链接（格式：https://x.com/用户名/status/数字）

请提供3条最热门的AI相关推文，必须有完整x.com链接！请用中文。"""

    return call_api(prompt)


def get_account_recent_ai_posts(username: str, days: int = 3) -> str:
    """获取指定账号近期的 AI 相关推文"""
    prompt = f"""请搜索 X (Twitter) 上 @{username} 最近 {days} 天内发布的与 AI 相关的推文。

【必须输出该博主发的与AI相关的具体推文】
每条包含：
1. 推文摘要
2. 推文链接（必须是 x.com/status/xxx 格式）
3. 互动数据

如果没有AI相关推文，请说明。请用中文回复。"""

    return call_api(prompt)


def get_ai_posts_from_list(accounts: list, days: int = 3) -> dict:
    """从关注列表获取所有博主的 AI 相关推文"""
    results = {}
    
    for account in accounts:
        username = account["username"]
        category = account["category"]
        print(f"正在获取 @{username} 的推文...")
        
        try:
            content = get_account_recent_ai_posts(username, days)
            results[username] = {
                "category": category,
                "content": content
            }
        except Exception as e:
            results[username] = {
                "category": "category",
                "error": str(e)
            }
    
    return results


def main():
    """获取关注列表推文"""
    import json
    from datetime import datetime, timedelta
    
    # 读取账号列表（保持原格式）
    accounts_file = os.path.join(os.path.dirname(__file__), "..", "data", "twitter_accounts.json")
    with open(accounts_file, "r") as f:
        accounts = json.load(f)
    
    # 时间筛选：只获取近 N 天的推文
    DAYS = 3
    cutoff = datetime.now() - timedelta(days=DAYS)
    
    # 根据 API_PROVIDER 选择获取方式
    if API_PROVIDER == "tikhub":
        results = {}
        for account in accounts:
            username = account["username"]
            category = account["category"]
            print(f"正在通过 TikHub API 获取 @{username} 的推文...")
            
            try:
                result = call_tikhub_user_tweets(username, limit=50)
                tweets = parse_tikhub_tweets(result, filter_retweets=True)
                
                if tweets and "error" not in tweets[0]:
                    # 过滤近期的推文
                    recent_tweets = []
                    for tweet in tweets:
                        try:
                            tweet_date = datetime.strptime(tweet['created_at'], '%a %b %d %H:%M:%S %z %Y')
                            if tweet_date.replace(tzinfo=None) >= cutoff:
                                recent_tweets.append(tweet)
                        except:
                            recent_tweets.append(tweet)  # 保留无法解析日期的推文
                    
                    results[username] = {
                        "category": category,
                        "tweets": recent_tweets[:1],  # 每个账号只取最近1条
                        "count": len(recent_tweets)
                    }
                else:
                    # 尝试
                    error_msg = result.get("data", {}).get("message") or result.get("detail") or (tweets[0].get("error") if tweets else "Unknown error")
                    results[username] = {
                        "category": category,
                        "error": error_msg
                    }
            except Exception as e:
                results[username] = {
                    "category": category,
                    "error": str(e)
                }
        
        print(json.dumps(results, ensure_ascii=False, indent=2))
        
        # 保存到文件
        output_file = os.path.join(os.path.dirname(SCRIPT_DIR), "data", "x_tweets.json")
        with open(output_file, "w", encoding="utf-8") as f:
            f.write(json.dumps(results, ensure_ascii=False, indent=2))
    else:
        # 获取推文 (旧逻辑)
        result = get_ai_posts_from_list(accounts, days=DAYS)
        print(json.dumps(result, ensure_ascii=False, indent=2))
        
        # 保存到文件
        output_file = os.path.join(os.path.dirname(SCRIPT_DIR), "data", "x_tweets.json")
        with open(output_file, "w", encoding="utf-8") as f:
            f.write(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
