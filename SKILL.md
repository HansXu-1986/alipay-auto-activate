---
name: alipay-auto-activate
description: 支付宝收款自动激活 Pro 版工具，无需自己的服务器，用 GitHub Gist 存储激活码，技能自动验证
version: 1.0.0
author: HansXu-1986
license: MIT
---

# 💳 alipay-auto-activate - 支付宝收款自动激活 Pro 版工具

专为 OpenClaw Skill 作者打造，**不需要你有自己的服务器**，使用 GitHub Gist 存储激活码列表，技能自动验证。

## ✨ 特性

- 🚀 **无需服务器** - 全程使用 GitHub Gist，不需要你有云服务器
- 🔐 **严格验证** - 只有真正付款的订单号才能激活
- 🤖 **一键添加** - 在 OpenClaw 里一句话就能添加激活码到 Gist
- 📝 **自动拉取** - 付费技能自动拉取最新激活列表验证
- 🔑 **安全认证** - 使用 GitHub PAT 认证，只有你能修改
- 🎯 **简单易用** - 配置一次就能用

## When to use

Use this skill when:

1. 你开发了一个 OpenClaw Skill，有免费基础版和付费 Pro 版
2. 你使用支付宝收款，想要自动验证激活码
3. 你**没有自己的服务器**来部署 webhook
4. 你希望自动化激活流程，不用每次手动编辑 Gist

## Instructions

### 🔐 首次配置

1. **创建 GitHub Gist**:
   - 登录 GitHub → 创建一个新 Gist
   - 文件名为 `activated-codes.json`
   - 初始内容：
   ```json
   {
     "activated_codes": []
   }
   ```
   - 点击 "Create public gist"

2. **获取 Gist 原始 URL**:
   - 创建好后，点击 "Raw" 按钮 → 复制浏览器地址栏 URL
   - 这个就是 `pro_activation_list_url`

3. **配置本技能**:
   - 在 `config.json` 填入：
   ```json
   {
     "github_token": "your-github-personal-access-token",
     "gist_id": "your-gist-id"
   }
   ```
   - `github_token`: 你的 GitHub PAT（需要 gist 权限）
   - `gist_id`: 从 Gist URL 获取，比如 `https://gist.github.com/HansXu-1986/abc123def` → gist_id 就是 `abc123def`

### ➕ 添加新激活码（当有人付款后）

当用户付款给你后，你只需要说：

> "用 alipay-auto-activate 添加激活码 2026031612345678"

技能会：
1. 读取你的 Gist
2. 添加订单号到 `activated_codes` 列表
3. 自动更新 Gist 通过 GitHub API
4. 完成 ✅ 新用户现在就能用这个订单号激活了！

**全程只需要一句话，不需要你手动编辑 Gist！**

### 🔍 在你的付费技能中使用验证

在你的付费技能中，添加配置：

```json
{
  ...
  "pro_activation_code": "用户填写的订单号",
  "pro_activation_list_url": "https://gist.githubusercontent.com/你的github/你的gist-id/raw/main/activated-codes.json"
}
```

然后在验证时：
1. `alipay-auto-activate` 提供验证函数
2. 调用验证函数传入 `activation_code` 和 `list_url`
3. 返回 `true/false` 表示是否激活

示例：

```python
import requests
import json

def is_pro_activated(activation_code, activation_list_url):
    if not activation_code or activation_code.strip() == "":
        return False
    try:
        resp = requests.get(activation_list_url, timeout=10)
        data = resp.json()
        activated_codes = data.get("activated_codes", [])
        return activation_code in activated_codes
    except Exception as e:
        print(f"Verification failed: {e}")
        return False
```

## 配置

| 配置项 | 必填 | 说明 |
|--------|------|------|
| `github_token` | ✅ | GitHub Personal Access Token，需要 `gist` 权限 |
| `gist_id` | ✅ | 你的 Gist ID |

示例 `config.json`:

```json
{
  "github_token": "ghp_xxxxxxxxxxxxxxxxxxxxxxxxxxxx",
  "gist_id": "abc123def456ghi789jkl"
}
```

## 🔥 使用示例

### 添加激活码

```
> "alipay-auto-activate 添加激活码 2026031620234567"
```

返回：
```
✅ 激活码添加成功！
- Gist: https://gist.github.com/HansXu-1986/abc123def
- 新增激活码: 2026031620234567
- 当前已激活总数: 5
- 用户现在可以使用这个订单号激活 Pro 版了
```

### 列出所有激活码

```
> "alipay-auto-activate 列出所有激活码"
```

返回：
```
📋 已激活列表（共 5 个）:
1. 2026031612345678
2. 2026031612345679
3. 2026031612345680
...
```

### 删除激活码（很少用）

```
> "alipay-auto-activate 删除激活码 2026031612345678"
```

## 💰 定价

- 🎉 **完全免费** - 开源工具，帮助所有技能作者实现自动激活
- 如果对你有帮助，欢迎赞赏支持开发 👇

![支付宝赞赏码](https://pcsdata.baidu.com/thumbnail/0105b65d3hc459885de5ae19b517cfa7?fid=843748537-16051585-645516420529129&rt=pr&sign=FDTAER-yUdy3dSFZ0SVxtzShv1zcMqd-2sh4WyLvEGJkEXw3S2lFgGSAX8M%3D&expires=2h&chkv=0&chkbd=0&chkpc=&dp-logid=575398625919898124&dp-callid=0&time=1773633600&bus_no=26&size=c1600_u1600&quality=100&vuk=-&ft=video)

## 💬 反馈与建议

如果你使用中遇到问题，或者有好的建议，欢迎反馈：

- 🐛 **问题报告**: [点击这里报告 Bug](https://github.com/HansXu-1986/alipay-auto-activate/issues/new)
- 💡 **功能建议**: [点击这里提建议](https://github.com/HansXu-1986/alipay-auto-activate/issues/new)

感谢你的反馈，帮助我们变得更好 🙏

## Changelog

### 1.0.0 (2026-03-16)
- Initial release
- Support adding/listing/deleting activation codes via GitHub Gist
- No server required, just GitHub PAT
- Easy integration for any paid OpenClaw Skill
