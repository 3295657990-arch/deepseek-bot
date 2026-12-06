# DeepSeek × GitHub

把 DeepSeek 的 API 接进 GitHub Actions：仓库里开一个 Issue，机器人自动用 DeepSeek 回答并回帖；也可以手动运行。

## 它做什么

- **开 Issue 自动回答**：新建 Issue 后，工作流调用 DeepSeek API，把回答以评论形式发回该 Issue。
- **手动提问**：在 Actions 页面点 `DeepSeek 助手` → `Run workflow`，输入问题，回答会显示在运行摘要里。

## 一次性配置（只有一步）

1. 打开仓库的 **Settings → Secrets and variables → Actions**
2. 点 **New repository secret**
3. Name 填 `DEEPSEEK_API_KEY`，Secret 填你的 DeepSeek API Key（`sk-` 开头）
4. 保存

> 密钥只存在 GitHub 的加密 Secret 里，不会出现在代码、日志或提交记录中。

## 怎么用

**方式一：开 Issue**
新建一个 Issue，标题写你的问题，几秒后机器人会回复。

**方式二：手动运行**
Actions → DeepSeek 助手 → Run workflow → 输入问题 → Run。

**方式三：本地跑**
```bash
export DEEPSEEK_API_KEY=sk-...
python3 scripts/ask_deepseek.py "用一句话解释什么是 GitHub Actions"
```

## 文件结构

```
.github/workflows/deepseek.yml   # 工作流：什么时候调、调完做什么
scripts/ask_deepseek.py          # 调 DeepSeek API 的脚本（只依赖标准库）
```

## 换成别的用途

- 想让它做 **PR 代码审查**：把触发条件改成 `pull_request`，把 diff 作为问题传进去。
- 想定时生成日报：加 `schedule: - cron: '0 1 * * *'`。
- 想换模型：设置环境变量 `DEEPSEEK_MODEL=deepseek-reasoner`。
