#!/usr/bin/env bash
# 在 WSL 中启动本地 HTTP 服务，并尝试用 Windows 默认浏览器打开硬件页。
# 用法：./hardware/serve.sh
# 可选：PORT=8000 ./hardware/serve.sh
set -euo pipefail

cd "$(dirname "$0")/.."
PORT="${PORT:-8000}"
URL="http://localhost:${PORT}/hardware/"

echo "Hardware page: $URL"
echo "WSL IP URL:    http://$(hostname -I | awk '{print $1}'):${PORT}/hardware/"
echo "Press Ctrl+C to stop."
echo

python3 -m http.server "$PORT" --bind 0.0.0.0 &
SERVER_PID=$!
trap 'kill "$SERVER_PID" 2>/dev/null || true' EXIT
sleep 1

if command -v cmd.exe >/dev/null 2>&1; then
  cmd.exe /c start "" "$URL" >/dev/null 2>&1 || true
elif [ -x /mnt/c/Windows/System32/cmd.exe ]; then
  /mnt/c/Windows/System32/cmd.exe /c start "" "$URL" >/dev/null 2>&1 || true
else
  echo "cmd.exe not found; open the URL above manually in Windows."
fi

wait "$SERVER_PID"
