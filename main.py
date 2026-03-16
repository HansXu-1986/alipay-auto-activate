#!/usr/bin/env python3
"""
Main entry point for alipay-auto-activate skill
Handles natural language commands
"""

import json
import sys
import os
from alipay_auto_activate import AlipayAutoActivate, format_activation_list


def load_config():
    """Load configuration from config.json"""
    config_path = os.path.join(os.path.dirname(__file__), "config.json")
    try:
        with open(config_path, "r") as f:
            return json.load(f)
    except Exception as e:
        return None, f"Error loading config: {e}"


def handle_command(command: str, args: list):
    """Handle user command"""
    config, error = load_config()
    if error:
        return f"❌ {error}\n\n请先配置 config.json: github_token, gist_id"
    
    github_token = config.get("github_token", "").strip()
    gist_id = config.get("gist_id", "").strip()
    
    if not github_token or not gist_id:
        return "❌ 配置不完整，请在 config.json 中填写 github_token 和 gist_id"
    
    aa = AlipayAutoActivate(github_token, gist_id)
    
    if command in ["add", "添加", "增加", "新增"]:
        if not args:
            return "❌ 请提供激活码，格式: alipay-auto-activate 添加激活码 订单号"
        code = args[0].strip()
        success, msg = aa.add_activation_code(code)
        if success:
            return f"✅ {msg}"
        else:
            return f"❌ {msg}"
    
    elif command in ["delete", "remove", "删除", "移除"]:
        if not args:
            return "❌ 请提供要删除的激活码，格式: alipay-auto-activate 删除激活码 订单号"
        code = args[0].strip()
        success, msg = aa.delete_activation_code(code)
        if success:
            return f"✅ {msg}"
        else:
            return f"❌ {msg}"
    
    elif command in ["list", "ls", "列出", "列表"]:
        codes, error = aa.get_activated_codes()
        if error:
            return f"❌ {error}"
        return format_activation_list(codes)
    
    elif command in ["verify", "检查", "验证"]:
        if not args:
            return "❌ 请提供要验证的激活码"
        code = args[0].strip()
        # For public verification, you need the raw Gist URL
        # This is mainly for other skills to use
        return "🔍 公共验证需要提供激活列表 URL，请在你的技能中调用 verify_activation 方法"
    
    else:
        return """🤔 支持的命令:

- `alipay-auto-activate 添加激活码 订单号` → 添加新激活码
- `alipay-auto-activate 删除激活码 订单号` → 删除激活码
- `alipay-auto-activate 列出所有激活码` → 列出所有已激活码

示例:
> alipay-auto-activate 添加激活码 2026031612345678
"""


def parse_command(user_input: str) -> tuple:
    """Parse user input into command and args"""
    words = user_input.strip().split()
    words = [w for w in words if w.strip()]
    
    if not words:
        return None, []
    
    # Find command keywords
    if any(c in "".join(words).lower() for c in ["添加", "add", "新增"]):
        # Find the activation code (last word)
        code = words[-1]
        return "add", [code]
    
    elif any(c in "".join(words).lower() for c in ["删除", "delete", "remove"]):
        code = words[-1]
        return "delete", [code]
    
    elif any(c in "".join(words).lower() for c in ["列表", "list", "ls", "列出"]):
        return "list", []
    
    elif any(c in "".join(words).lower() for c in ["验证", "verify", "检查"]):
        code = words[-1]
        return "verify", [code]
    
    # Default: try to detect
    if "激活码" in user_input and ("添加" in user_input or "加" in user_input):
        # Extract activation code after "激活码"
        parts = user_input.split("激活码")
        if len(parts) > 1:
            code = parts[-1].strip()
            if code:
                return "add", [code]
    
    return None, []


if __name__ == "__main__":
    if len(sys.argv) > 1:
        # Command line mode
        user_input = " ".join(sys.argv[1:])
    else:
        # Read from stdin
        user_input = sys.stdin.read().strip()
    
    command, args = parse_command(user_input)
    if not command:
        print("""🤔 支持的命令格式:

- 添加新激活码: `添加激活码 订单号`
- 删除激活码: `删除激活码 订单号`
- 列出所有: `列出所有激活码`

示例:
添加激活码 2026031612345678
""")
        sys.exit(1)
    
    result = handle_command(command, args)
    print(result)
