# 网页端

四六级助手的唯一前端工程，纯静态、无依赖、无构建。本目录整体作为 GitHub Pages 发布产物。

## 运行

```bash
python -m http.server 8000
```

打开 <http://localhost:8000>。也可直接从仓库根目录运行 `bash 12-本地运行/运行.sh serve`。

## 目录导航

| 路径 | 职责 |
| --- | --- |
| [index.html](index.html) | 应用入口页，按顺序加载词库、例句与逻辑脚本。 |
| [favicon.svg](favicon.svg) | 浏览器标签页简化图标（白卡 "4/6"）。 |
| [CNAME](CNAME) | GitHub Pages 自定义域名：`siliujizhushou.nanyuai.top`。 |
| [assets/app.js](assets/app.js) | 应用逻辑：复习排程、卡片渲染、发音、词库、统计、导入导出。 |
| [assets/style.css](assets/style.css) | 响应式样式与主题变量。 |
| [data/p1.js](data/p1.js) | 词条 1–100（核心高频，星级 5）。 |
| [data/p2.js](data/p2.js) | 词条 101–200。 |
| [data/p3.js](data/p3.js) | 词条 201–400。 |
| [data/p4.js](data/p4.js) | 词条 401–600。 |
| [data/p5.js](data/p5.js) | 词条 601–800。 |
| [data/s1.js](data/s1.js) – [data/s5.js](data/s5.js) | 例句与中文翻译，键为单词，与词条一一对应。 |

返回[上级目录](../README.md)。
