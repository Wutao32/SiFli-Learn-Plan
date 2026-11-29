#!/usr/bin/env bash
# 安装 openvela 黄山派构建所需的用户级 host 工具。
# 用法：./openvela/setup-host-tools.sh
# 可选：OPENVELA_WORKSPACE=/path/to/openvela
set -euo pipefail

WORKSPACE="${OPENVELA_WORKSPACE:-$HOME/openvela}"
BIN="$HOME/.local/bin"
GIT_LFS_VERSION="${GIT_LFS_VERSION:-3.8.1}"

mkdir -p "$BIN"
export PATH="$BIN:$PATH"

echo "== workspace: $WORKSPACE"
[ -d "$WORKSPACE/.repo" ] || { echo "ERROR: $WORKSPACE 不是 openvela repo 工作区"; exit 1; }

echo "== git-lfs"
if ! command -v git-lfs >/dev/null 2>&1; then
  tmp="$(mktemp -d)"
  url="https://github.com/git-lfs/git-lfs/releases/download/v${GIT_LFS_VERSION}/git-lfs-linux-amd64-v${GIT_LFS_VERSION}.tar.gz"
  echo "downloading $url"
  curl -fL --retry 3 --connect-timeout 20 -o "$tmp/git-lfs.tar.gz" "$url"
  tar xf "$tmp/git-lfs.tar.gz" -C "$tmp"
  cp "$(find "$tmp" -maxdepth 2 -name git-lfs -type f | head -1)" "$BIN/git-lfs"
  chmod +x "$BIN/git-lfs"
  rm -rf "$tmp"
fi
git lfs version
git lfs install --skip-repo

echo "== host C/C++ compiler (Zig wrappers)"
if ! command -v cc >/dev/null 2>&1; then
  ZIG="$(find "$HOME/.local/share/uv/tools/ziglang" -path '*/ziglang/zig' -type f 2>/dev/null | head -1 || true)"
  if [ -z "$ZIG" ]; then
    echo "ERROR: 未找到 Zig。请先安装：uv tool install ziglang"
    exit 1
  fi
  echo "using zig: $ZIG"
  for name in cc gcc c++ g++ clang clang++; do
    case "$name" in
      c++|g++|clang++) mode="c++" ;;
      *) mode="cc" ;;
    esac
    cat > "$BIN/$name" <<EOF
#!/bin/sh
exec "$ZIG" $mode "\$@"
EOF
    chmod +x "$BIN/$name"
  done
fi
cc --version | head -1

echo "== binutils aliases for host QuickJS"
ln -sf /usr/bin/ar "$BIN/gcc-ar"
ln -sf /usr/bin/ranlib "$BIN/gcc-ranlib"
ln -sf /usr/bin/nm "$BIN/gcc-nm"

echo "== Git LFS libraries"
cd "$WORKSPACE/vendor/sifli/boards/sf32lb52/libs"
if [ "$(head -c 7 nsh_cmake/libgui_wrapper.a 2>/dev/null || true)" = "version" ]; then
  echo "LFS pointer detected, pulling..."
  git lfs pull
else
  echo "LFS library already materialized."
fi
ls -lh nsh_cmake/libgui_wrapper.a

echo "== done"
echo "PATH hint: export PATH=\"$BIN:$WORKSPACE/prebuilts/cmake/linux-x86_64/bin:$WORKSPACE/prebuilts/build-tools/linux-x86_64/bin:\$PATH\""
