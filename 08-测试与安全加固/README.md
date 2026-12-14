# 08-测试与安全加固

## 目录导航

功能校验与发布前检查。当前为纯静态站点，校验脚本只依赖 Python 标准库。

| 路径 | 职责 |
| --- | --- |
| [verify_site.py](verify_site.py) | 校验网页端必备文件、CNAME、index.html 引用、800 词条与例句一一对应及 app.js 语法。 |

使用方式：`python 08-测试与安全加固/verify_site.py`（或 `bash 12-本地运行/运行.sh verify`）。检查项与手工验收清单见 [测试文档](../01-需求与架构设计/06-测试文档/测试文档.md)。

返回[仓库首页](../README.md)。
