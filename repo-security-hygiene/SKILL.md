---
name: repo-security-hygiene
description: 代码仓库推送或开源发布前的隐私与密钥安全体检技能。自动排查硬编码 API Key、JSONBin/图床密钥、云服务器公网 IP、个人 Wi-Fi 凭据与误提交的构建缓存。
---

# 仓库开源发布安全与隐私体检

在将项目设为 Public 或推送新版本前，必须逐项执行以下零信任自检清单，防止凭据、服务器 IP 或本地缓存泄露。

## 1. 高危敏感特征必查清单

1. **AI 与云服务密钥**：
   - `sk-[A-Za-z0-9]{20,}`（OpenAI / DeepSeek / 兼容网关 Key）
   - `ghp_` / `gho_` / `github_pat_`（GitHub Token）
   - `AIza[0-9A-Za-z\-_]{35}`（Google / Gemini Key）
2. **纯前端无后端项目高频暗坑**：
   - JSONBin Master/Access Key（特征：`$2a$10$...` 或 `$2b$10$...`）
   - ImgBB / 图床 32 位十六进制 Key
   - **正确做法**：改为首次打开从 `localStorage` 读取或弹窗输入，绝不写入 HTML 常量。
3. **基础设施与硬件项目高频暗坑**：
   - **云服务器公网 IPv4 地址**：尤其注意 Chrome 扩展 `manifest.json` 的 `host_permissions`、前端默认 `API_BASE_URL`、部署脚本 `setup.sh` / `.bat`；公开版应统一替换为占位符或可配置域名。
   - **ESP32 / IoT Wi-Fi 账号密码**：提交 `wifi_config.example.py`，并将真实 `wifi_config.py` 列入 `.gitignore`。
   - **旧仓库/个人账号残留链接**：检查 `README.md` 与 `package.json` 中的 Releases 下载链接和作者标识是否与当前发布账号一致。
4. **构建产物与依赖噪音**：
   - 确保 `.gitignore` 覆盖：`.env`、`node_modules/`、`__pycache__/`、`.vite/`、`dist/`、`release/`、`*.pcm`（含个人语音录音）。

## 2. 历史记录止损原则

- 一旦真实密钥曾进入过任意历史 Commit，**仅在最新 Commit 中删掉是不够的**：必须**立即前往对应平台吊销/轮换（Revoke & Rotate）旧密钥**，再视情况使用 `git filter-repo` 清理历史。
