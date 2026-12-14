# 09-容器化与 CI／CD

## 目录导航

四六级助手不使用容器，也没有构建步骤。持续发布由 GitHub Actions 完成，工作流位于仓库根目录 `.github/workflows`。

| 路径 | 职责 |
| --- | --- |
| [.github/workflows/pages.yml](../../.github/workflows/pages.yml) | 推送到 `main` 且网页端变更时，上传 `02-前端多端/网页端/` 并部署到 GitHub Pages。 |
| [.github/workflows/README.md](../../.github/workflows/README.md) | 工作流清单与说明。 |

发布配置细节见 [部署运维文档](../01-需求与架构设计/07-部署运维文档/部署运维文档.md)。GitHub Pages 的发布源需设置为 GitHub Actions（`build_type: workflow`）。

返回[仓库首页](../README.md)。
