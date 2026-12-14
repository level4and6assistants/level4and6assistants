# 文件用途：校验网页端静态资源、域名配置与词库/例句数据完整性。

"""四六级助手静态校验脚本（仅使用标准库）。

检查项：
1. 网页端必备文件齐全；
2. CNAME 与线上自定义域名一致；
3. index.html 引用的相对路径资源全部存在；
4. 词条 800 条、例句 800 条且一一对应；
5. 存在 Node 时对 assets/app.js 做语法检查。
"""

from __future__ import annotations

import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
WEB = ROOT / "02-前端多端" / "网页端"
EXPECTED_DOMAIN = "siliujizhushou.nanyuai.top"
EXPECTED_WORDS = 800

errors: list[str] = []


def check(cond: bool, ok_msg: str, err_msg: str) -> None:
    if cond:
        print(f"[通过] {ok_msg}")
    else:
        print(f"[失败] {err_msg}")
        errors.append(err_msg)


def main() -> int:
    required = [
        "index.html",
        "favicon.svg",
        "CNAME",
        "assets/app.js",
        "assets/style.css",
        *[f"data/p{i}.js" for i in range(1, 6)],
        *[f"data/s{i}.js" for i in range(1, 6)],
    ]
    missing = [name for name in required if not (WEB / name).is_file()]
    check(not missing, f"必备文件齐全（{len(required)} 个）", f"缺少文件：{', '.join(missing)}")

    cname = (WEB / "CNAME").read_text(encoding="utf-8").strip() if (WEB / "CNAME").is_file() else ""
    check(cname == EXPECTED_DOMAIN, f"CNAME = {EXPECTED_DOMAIN}", f"CNAME 应为 {EXPECTED_DOMAIN}，实际为 {cname!r}")

    html = (WEB / "index.html").read_text(encoding="utf-8")
    refs = re.findall(r'(?:href|src)="([^"]+)"', html)
    local_refs = [r for r in refs if not re.match(r"^(https?:|//|#|data:|mailto:)", r)]
    broken = [r for r in local_refs if not (WEB / r).is_file()]
    check(not broken, f"index.html 引用的 {len(local_refs)} 个本地资源均存在", f"index.html 引用缺失：{', '.join(broken)}")

    words: list[str] = []
    for i in range(1, 6):
        p = WEB / "data" / f"p{i}.js"
        if not p.is_file():
            continue
        for line in p.read_text(encoding="utf-8").splitlines():
            m = re.match(r'^\["([^"]+)"\s*,', line.strip())
            if m:
                words.append(m.group(1))
    check(len(words) == EXPECTED_WORDS, f"词条共 {len(words)} 条", f"词条应为 {EXPECTED_WORDS} 条，实际 {len(words)} 条")
    dup = sorted({w for w in words if words.count(w) > 1})
    check(not dup, "词条无重复", f"重复词条：{', '.join(dup[:10])}")

    sents: dict[str, list[str]] = {}
    for i in range(1, 6):
        p = WEB / "data" / f"s{i}.js"
        if not p.is_file():
            continue
        for line in p.read_text(encoding="utf-8").splitlines():
            m = re.match(r'^"([^"]+)"\s*:\s*\[(.*)\]\s*,?\s*$', line.strip())
            if m:
                sents[m.group(1)] = [m.group(2)]
    check(len(sents) == EXPECTED_WORDS, f"例句共 {len(sents)} 条", f"例句应为 {EXPECTED_WORDS} 条，实际 {len(sents)} 条")
    no_sent = [w for w in words if w not in sents]
    extra = [w for w in sents if w not in set(words)]
    check(not no_sent and not extra, "词条与例句一一对应", f"缺例句的词：{', '.join(no_sent[:10])}；无对应词条的例句：{', '.join(extra[:10])}")

    node = shutil.which("node")
    if node:
        app_js = WEB / "assets" / "app.js"
        r = subprocess.run([node, "--check", str(app_js)], capture_output=True, text=True)
        check(r.returncode == 0, "assets/app.js 语法检查通过", f"app.js 语法错误：{r.stderr.strip()[:200]}")
    else:
        print("[跳过] 未检测到 Node，跳过 app.js 语法检查")

    if errors:
        print(f"\n校验失败：{len(errors)} 项未通过")
        return 1
    print("\n全部校验通过")
    return 0


if __name__ == "__main__":
    sys.exit(main())
