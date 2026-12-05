#!/usr/bin/env bash
# Cài Conftest (policy engine của POL-007, ADR-0004) phiên bản GHIM, kiểm tra SHA-256 trước khi dùng.
# Dùng trong CI Linux x86_64:
#   bash automation/install-conftest.sh "$RUNNER_TEMP/bin" && echo "$RUNNER_TEMP/bin" >> "$GITHUB_PATH"
# Nâng phiên bản: đổi VERSION + SHA256 theo checksums.txt của bản phát hành, ghi CHANGELOG.
set -euo pipefail

VERSION="0.71.1"
SHA256="c3f6b2a753bd56e377a1e51a95ae3e057f926f2e9139f7d5b5dfbbaf810f7985"   # conftest_${VERSION}_Linux_x86_64.tar.gz
DEST="${1:-$HOME/.local/bin}"

case "$(uname -s)-$(uname -m)" in
  Linux-x86_64) ;;
  *) echo "install-conftest.sh chỉ hỗ trợ Linux x86_64; nền tảng khác cài thủ công (đúng VERSION=$VERSION)." >&2; exit 2 ;;
esac

tmp=$(mktemp -d)
trap 'find "$tmp" -mindepth 1 -delete; rmdir "$tmp"' EXIT
archive="conftest_${VERSION}_Linux_x86_64.tar.gz"
curl -fsSL -o "$tmp/$archive" "https://github.com/open-policy-agent/conftest/releases/download/v${VERSION}/${archive}"
echo "${SHA256}  $tmp/$archive" | sha256sum -c - >/dev/null || { echo "SHA-256 không khớp — dừng." >&2; exit 1; }
tar -xzf "$tmp/$archive" -C "$tmp" conftest
mkdir -p "$DEST"
install -m 0755 "$tmp/conftest" "$DEST/conftest"
"$DEST/conftest" --version | head -1
