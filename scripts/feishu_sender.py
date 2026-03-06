#!/usr/bin/env python3
"""
飞书 Webhook 发送器 - 卡片格式
将 Markdown 内容转换为飞书 interactive 卡片格式并发送
"""

import json
import re
import sys
import urllib.request
import urllib.error
import os
from typing import List, Dict, Any

# 读取 .env 文件
def load_env():
    """从 .env 文件加载环境变量"""
    env_file = os.path.join(os.path.dirname(__file__), '..', '.env')
    if os.path.exists(env_file):
        with open(env_file, 'r') as f:
            for line in f:
                line = line.strip()
                if line and not line.startswith('#') and '=' in line:
                    key, value = line.split('=', 1)
                    os.environ.setdefault(key, value)

load_env()

# Webhook URL (从环境变量或 .env 读取)
WEBHOOK_URL = os.environ.get("FEISHU_WEBHOOK_URL", "")


def build_feishu_interactive(markdown: str) -> Dict[str, Any]:
    """构建飞书 interactive 卡片消息"""
    
    lines = markdown.strip().split('\n')
    elements = []
    
    # 用于累积当前分类的内容
    current_section = []
    in_section = False
    
    for line in lines:
        line = line.rstrip()
        
        # 跳过开头的标题
        if line.startswith('## 今日AI热点') or line.startswith('# 今日AI热点'):
            continue
        
        # 遇到分割线 - 用 Lark MD 的分隔线语法
        if line == '---' or line == '***':
            # 先把当前累积的内容添加为元素
            if current_section:
                content_text = '\n'.join(current_section).strip()
                if content_text:
                    elements.append({
                        "tag": "div",
                        "text": {
                            "tag": "lark_md",
                            "content": content_text
                        }
                    })
                current_section = []
            # 添加分隔线（用飞书原生 hr 元素）
            elements.append({"tag": "hr"})
            continue
        
        # 匹配 ### 类别标题
        match = re.match(r'^###\s+(.+)$', line)
        if match:
            # 先把之前累积的内容添加
            if current_section:
                content_text = '\n'.join(current_section).strip()
                if content_text:
                    elements.append({
                        "tag": "div",
                        "text": {
                            "tag": "lark_md",
                            "content": content_text
                        }
                    })
                # 添加分隔线（用飞书原生 hr 元素）
                elements.append({"tag": "hr"})
                current_section = []
            
            title = match.group(1).strip()
            current_section.append(f"**{title}**\n")
            continue
        
        # 匹配 ## 二级标题
        match = re.match(r'^##\s+(.+)$', line)
        if match:
            if current_section:
                content_text = '\n'.join(current_section).strip()
                if content_text:
                    elements.append({
                        "tag": "div",
                        "text": {
                            "tag": "lark_md",
                            "content": content_text
                        }
                    })
                current_section = []
            
            title = match.group(1).strip()
            current_section.append(f"**{title}**\n")
            continue
        
        # 列表项
        if line.startswith('- '):
            line = '• ' + line[2:]
        
        # 数字列表
        num_match = re.match(r'^(\d+)\.\s+(.*)', line)
        if num_match:
            num, rest = num_match.groups()
            line = f"{num}. {rest}"
        
        if line:
            current_section.append(line)
    
    # 添加最后累积的内容
    if current_section:
        content_text = '\n'.join(current_section).strip()
        if content_text:
            elements.append({
                "tag": "div",
                "text": {
                    "tag": "lark_md",
                    "content": content_text
                }
            })
    
    # 提取主标题
    title_match = re.search(r'## (.+)', markdown)
    title = title_match.group(1) if title_match else "今日AI热点"
    
    return {
        "msg_type": "interactive",
        "card": {
            "header": {
                "title": {
                    "tag": "plain_text",
                    "content": title
                },
                "template": "blue"
            },
            "elements": elements
        }
    }


def send_to_feishu(webhook_url: str, payload: Dict[str, Any]) -> bool:
    """发送消息到飞书 webhook"""
    try:
        data = json.dumps(payload, ensure_ascii=False).encode('utf-8')
        req = urllib.request.Request(
            webhook_url,
            data=data,
            headers={'Content-Type': 'application/json'}
        )
        with urllib.request.urlopen(req) as response:
            result = json.loads(response.read().decode('utf-8'))
            if result.get('code') == 0:
                return True
            else:
                print(f"发送失败: {result.get('msg')}")
                return False
    except Exception as e:
        print(f"发送失败: {e}")
        return False


def main():
    if len(sys.argv) < 2:
        print("用法: python feishu_sender.py <markdown文件>")
        sys.exit(1)
    
    markdown_file = sys.argv[1]
    
    # 读取 markdown 文件
    try:
        with open(markdown_file, 'r', encoding='utf-8') as f:
            markdown = f.read()
    except FileNotFoundError:
        print(f"文件不存在: {markdown_file}")
        sys.exit(1)
    
    # 构建卡片消息
    payload = build_feishu_interactive(markdown)
    
    print("发送中...")
    if send_to_feishu(WEBHOOK_URL, payload):
        print("✅ 发送成功！")
    else:
        print("❌ 发送失败")


if __name__ == "__main__":
    main()
