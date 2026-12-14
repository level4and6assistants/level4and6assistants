# GitHub Pages 部署说明

> 文档概述 · 四六级助手静态站点的发布配置与操作步骤。
> 版本或状态 · v1 · 2026-12-15

## 发布配置

| 项 | 值 |
| --- | --- |
| 仓库 | `level4and6assistants/level4and6assistants` |
| 分支 | `main` |
| 发布源 | GitHub Actions（`build_type: workflow`），工作流 `.github/workflows/pages.yml` |
| 发布目录 | `02-前端多端/网页端/` |
| 自定义域名 | `siliujizhushou.nanyuai.top`（同时写入 `网页端/CNAME`） |
| DNS 服务商 | 阿里云云解析（`nanyuai.top`） |

## 首次配置（已完成）

1. 在仓库 Settings → Pages 将 Build and deployment 的 Source 设为 **GitHub Actions**。
2. 设置 Custom domain 为 `siliujizhushou.nanyuai.top`，域名会写入 `网页端/CNAME`。
3. 在阿里云解析添加记录：类型 `CNAME`、主机记录 `siliujizhushou`、记录值 `level4and6assistants.github.io`。
4. 推送 `main` 触发工作流，等待部署成功后访问线上地址；证书签发完成后在 Pages 设置中开启 Enforce HTTPS。

## 日常发布

直接推送 `main` 即可，工作流仅在 `02-前端多端/网页端/**` 或工作流文件变更时触发，也可在 Actions 页手动运行 `Deploy Pages`。

## 验证

- `gh run list --workflow=pages.yml --limit 3` 查看最近运行。
- `curl -I https://siliujizhushou.nanyuai.top/` 应返回 200。
- 本机代理若返回 502（`os error 11001`），为该代理 DNS 未解析新域名，刷新代理 DNS 或关闭代理验证。
