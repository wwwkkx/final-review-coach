#!/bin/sh
cd "$(dirname "$0")" || exit 1
if command -v python3 >/dev/null 2>&1; then exec python3 serve.py "$@"; fi
echo "没有找到 Python 3。请先安装，或直接双击 index.html（不接入模型也能用）。"
exit 1
