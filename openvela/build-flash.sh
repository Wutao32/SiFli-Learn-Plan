#!/usr/bin/env bash
# 构建并烧录黄山派 openvela NSH，然后等待 NSH 自检。
# 用法：./openvela/build-flash.sh
# 可选：OPENVELA_WORKSPACE / OPENVELA_PORT / OPENVELA_JOBS / OPENVELA_FLASH_BAUD
set -euo pipefail

WORKSPACE="${OPENVELA_WORKSPACE:-$HOME/openvela}"
PORT="${OPENVELA_PORT:-/dev/ttyUSB0}"
JOBS="${OPENVELA_JOBS:-8}"
FLASH_BAUD="${OPENVELA_FLASH_BAUD:-460800}"
BOARD_CONFIG="vendor/sifli/boards/sf32lb52/lckfb_huangshan_pi/configs/nsh"
BUILD_DIR="$WORKSPACE/cmake_out/lckfb_huangshan_pi_nsh"
BIN="$HOME/.local/bin"

[ -d "$WORKSPACE/.repo" ] || { echo "ERROR: $WORKSPACE 不是 openvela 工作区"; exit 1; }
[ -e "$PORT" ] || { echo "ERROR: 串口不存在：$PORT（先 usbipd attach）"; exit 1; }

export PATH="$BIN:$WORKSPACE/prebuilts/cmake/linux-x86_64/bin:$WORKSPACE/prebuilts/build-tools/linux-x86_64/bin:$PATH"

echo "== build $BOARD_CONFIG (-j$JOBS)"
cd "$WORKSPACE"
./build.sh "$BOARD_CONFIG" --cmake -j"$JOBS"

[ -f "$BUILD_DIR/nuttx.bin" ] || { echo "ERROR: 未找到 $BUILD_DIR/nuttx.bin"; exit 1; }

SFTool="${SFTool:-$BIN/sftool}"
[ -x "$SFTool" ] || SFTool="$HOME/.sifli/tools/sftool/0.2.5/sftool"
[ -x "$SFTool" ] || { echo "ERROR: 未找到 sftool"; exit 1; }

echo "== flash $(basename "$BUILD_DIR/nuttx.bin") @ 0x12010000, $FLASH_BAUD"
cd "$BUILD_DIR"
"$SFTool" -c SF32LB52 -p "$PORT" -b "$FLASH_BAUD" \
  --before default_reset --after soft_reset \
  write_flash nuttx.bin@0x12010000

echo "== wait for NSH"
python3 "$(dirname "$0")/serial_nsh.py" --port "$PORT" --wait 45
