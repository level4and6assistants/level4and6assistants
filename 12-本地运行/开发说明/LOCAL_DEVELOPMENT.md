# 本地开发说明

四六级助手是纯静态网页，无依赖安装、无构建步骤。只需要 Python 3（起本地静态服务）和可选的 Node（`app.js` 语法检查）。

## 启动本地服务

```bash
bash 12-本地运行/运行.sh serve
# 或指定端口
PORT=8080 bash 12-本地运行/运行.sh serve
```

打开 <http://localhost:8000>。也可以直接进入 `02-前端多端/网页端/` 运行 `python -m http.server 8000`。

## 提交前校验

```bash
bash 12-本地运行/运行.sh verify
```

等价于 `python 08-测试与安全加固/verify_site.py`，检查必备文件、CNAME、`index.html` 引用、800 词条与例句配对以及 `app.js` 语法。

## 发布

推送到 `main` 即可，GitHub Actions 会自动把 `02-前端多端/网页端/` 部署到 <https://siliujizhushou.nanyuai.top/>。详见 [GitHub Pages 部署说明](../../10-部署上架/GitHub%20Pages%20部署说明.md)。

返回[上级目录](../README.md)。
