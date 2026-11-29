#!/usr/bin/env bash
# Copy hspi_demo into the openvela apps tree and enable it in the board defconfig.
set -euo pipefail

SRC="/home/sf/SiFli-Wiki/黄山派学习计划/openvela/apps/hspi_demo"
DST="/home/sf/openvela/apps/examples/hspi_demo"
DEF="/home/sf/openvela/vendor/sifli/boards/sf32lb52/lckfb_huangshan_pi/configs/nsh/defconfig"

if [[ ! -d "$(dirname "$DST")" ]]; then
  echo "error: openvela apps tree not found: $(dirname "$DST")" >&2
  exit 1
fi

mkdir -p "$DST"
cp -f "$SRC"/Kconfig "$SRC"/CMakeLists.txt "$SRC"/Make.defs "$SRC"/Makefile \
      "$SRC"/hspi_demo_main.c "$DST"/

for line in \
  'CONFIG_EXAMPLES_HSPI_DEMO=y' \
  'CONFIG_EXAMPLES_HSPI_DEMO_PROGNAME="hspi_demo"' \
  'CONFIG_EXAMPLES_HSPI_DEMO_PRIORITY=100' \
  'CONFIG_EXAMPLES_HSPI_DEMO_STACKSIZE=4096'
do
  grep -qxF "$line" "$DEF" || echo "$line" >> "$DEF"
done

echo "synced: $DST"
echo "enabled: CONFIG_EXAMPLES_HSPI_DEMO=y"
echo
echo "rebuild:"
echo "  cd /home/sf/openvela"
echo "  ./build.sh vendor/sifli/boards/sf32lb52/lckfb_huangshan_pi/configs/nsh --cmake -j8"
