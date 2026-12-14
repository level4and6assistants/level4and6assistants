# 03-API 网关

## 目录导航

四六级助手是纯静态站点，没有自建网关。静态资源托管、HTTPS 证书与自定义域名接入由 GitHub Pages 承担：请求经 `siliujizhushou.nanyuai.top` 的 CNAME 解析至 `level4and6assistants.github.io`。发布配置见 [发布工作流](../../.github/workflows/pages.yml) 与 [部署运维文档](../01-需求与架构设计/07-部署运维文档/部署运维文档.md)。

| 路径 | 职责 |
| --- | --- |
| — | 当前无网关配置文件；预留给后续如需 CDN、WAF 或反向代理时的配置与说明。 |

返回[仓库首页](../README.md)。
