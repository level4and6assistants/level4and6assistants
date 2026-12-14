# 文件用途：设置本地启动与校验所需的仓库路径和默认参数。

# shellcheck shell=bash

LOCAL_DIR="$(cd "$(dirname "${BASH_SOURCE[0]:-$0}")" && pwd)"
ROOT_DIR="$(cd "$LOCAL_DIR/.." && pwd)"
WEB_DIR="$ROOT_DIR/02-前端多端/网页端"
VERIFY_SCRIPT="$ROOT_DIR/08-测试与安全加固/verify_site.py"
PORT="${PORT:-8000}"
PYTHON="${PYTHON:-python}"

export ROOT_DIR WEB_DIR VERIFY_SCRIPT PORT PYTHON
