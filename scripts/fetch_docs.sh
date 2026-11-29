#!/usr/bin/env bash
# 下载黄山派/SF32LB52x 关键 PDF 到 资料/ 目录。
# 用法：在 黄山派学习计划/ 目录运行 ./scripts/fetch_docs.sh
set -euo pipefail

cd "$(dirname "$0")/.."
mkdir -p 资料

base="https://downloads.sifli.com"

fetch() {
  local name="$1" url="$2"
  echo "→ $name"
  curl -fL --retry 3 --connect-timeout 20 -o "资料/$name" "$url"
}

fetch "SF32LB52x-产品简介.pdf" \
  "$base/user%20manual/PB5201-SF32LB52x-%E4%BA%A7%E5%93%81%E7%AE%80%E4%BB%8B.pdf"

fetch "SF32LB52x-芯片技术规格书.pdf" \
  "$base/user%20manual/DS5201-SF32LB52x-%E8%8A%AF%E7%89%87%E6%8A%80%E6%9C%AF%E8%A7%84%E6%A0%BC%E4%B9%A6%20V2p5p3.pdf"

fetch "SF32LB52-MOD-1-模组规格书.pdf" \
  "$base/user%20manual/DS5203-SF32LB52-MOD-1%E6%8A%80%E6%9C%AF%E8%A7%84%E6%A0%BC%E4%B9%A6%20V0p3.pdf"

fetch "SF32LB52x-用户手册.pdf" \
  "$base/docs/user%20manual/SF32LB52x/UM5201-SF32LB52x-%E7%94%A8%E6%88%B7%E6%89%8B%E5%86%8C%20V0p8p8.pdf"

echo "完成。文件在：$(pwd)/资料"
