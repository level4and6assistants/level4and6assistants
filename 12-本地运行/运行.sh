#!/usr/bin/env bash
# 文件用途：四六级助手本地启动与校验的统一入口。

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]:-$0}")" && pwd)"
# shellcheck source=环境.sh
source "$SCRIPT_DIR/环境.sh"

usage() {
  cat <<EOF
用法: bash 12-本地运行/运行.sh <命令>

命令:
  help            显示本帮助
  serve [端口]    在网页端目录启动本地静态服务（默认端口 $PORT）
  verify          运行静态校验脚本（文件、CNAME、引用、800 词条与例句）
EOF
}

cmd="${1:-help}"
shift || true

case "$cmd" in
  help|-h|--help)
    usage
    ;;
  serve)
    port="${1:-$PORT}"
    echo "在 $WEB_DIR 启动本地服务: http://localhost:$port"
    cd "$WEB_DIR"
    exec "$PYTHON" -m http.server "$port"
    ;;
  verify)
    "$PYTHON" "$VERIFY_SCRIPT"
    ;;
  *)
    echo "未知命令: $cmd" >&2
    usage >&2
    exit 1
    ;;
esac
