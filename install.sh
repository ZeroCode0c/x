#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")"
python3 -c 'import sys; sys.exit(0 if sys.version_info >= (3,11) else "Python 3.11+ required")'
target="$HOME/.local/share/xarchive"
link="$HOME/.local/bin/x"
if [[ -e "$link" || -L "$link" ]]; then
    if [[ $(readlink "$link" || true) != "$target/run" ]]; then
        echo "Existing command left untouched: $link" >&2
        exit 1
    fi
fi
arch=$(uname -m)
case "$(uname -s)/$arch" in
    Linux/x86_64) hash=eaab9b997a823f584557ac5f85205105ae577a4c4fbd23926b686469cfa19881 ;;
    Linux/aarch64) hash=4619158de69e65e8d23147c3d8b46b116feb0259c8a1704df7d792394c2b5847 ;;
    *) echo "Requires Linux x86_64 or aarch64" >&2; exit 1 ;;
esac

temp=$(mktemp -d)
trap 'rm -rf "$temp"' EXIT
asset="ouch-$arch-unknown-linux-musl"
curl -fsSL --retry 3 "https://github.com/ouch-org/ouch/releases/download/0.8.3/$asset.tar.gz" -o "$temp/ouch.tar.gz"
printf '%s  %s\n' "$hash" "$temp/ouch.tar.gz" | sha256sum -c -
tar -xzf "$temp/ouch.tar.gz" -C "$temp" "$asset/ouch" "$asset/LICENSE"
"$temp/$asset/ouch" --version

mkdir -p "$HOME/.local/bin" "$target/bin"
python3 -m venv "$target/venv"
"$target/venv/bin/python" -m pip install --upgrade .
install -m 755 "$temp/$asset/ouch" "$target/bin/ouch"
install -m 644 "$temp/$asset/LICENSE" "$target/LICENSE.ouch"
cat >"$target/run" <<'SCRIPT'
#!/usr/bin/env bash
base="$HOME/.local/share/xarchive"
export PATH="$base/bin:$PATH"
exec "$base/venv/bin/x" "$@"
SCRIPT
chmod 755 "$target/run"
"$target/run" --formats
ln -sfnT "$target/run" "$link"
echo "Installed $link"
