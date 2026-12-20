set -euo pipefail
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
cd "$work"
mkdir "con espacios"
echo contenido > "con espacios/dato"
echo oculto > "con espacios/.oculto"
for ext in zip 7z tar tgz tbz tbz2 tlz4 txz tlzma tsz tzst tlz cbt cbz epub cb7 tar.gz.xz tar.{gz,bz,bz2,bz3,xz,lzma,lz,lz4,sz,zst,br}; do
  x "con espacios" "archivo.$ext"
  x "archivo.$ext" "salida-$ext/"
  cmp "con espacios/dato" "salida-$ext/con espacios/dato"
  x "archivo.$ext" "nuevo-$ext"
  cmp "con espacios/.oculto" "nuevo-$ext/.oculto"
  if x "con espacios" "archivo.$ext" <<< n; then exit 1; fi
done
echo error > roto.zip
if x roto.zip salida/; then exit 1; fi
if x inexistente salida/; then exit 1; fi
mkdir dos
echo uno > dos/uno
echo dos > dos/dos
tar -cf dos.tar -C dos uno dos
if x dos.tar resultado; then exit 1; fi
test ! -e resultado
x dos.tar resultado/
cmp dos/uno resultado/uno
cmp dos/dos resultado/dos
export XDG_CONFIG_HOME="$work/config"
unset X_LANG
x lang es
test "$(x lang)" = es
x --help | grep -F ORIGEN
X_LANG=en x --help | grep -F SOURCE
x lang --reset
test "$(LC_ALL=C x lang)" = en
if ! command -v unrar >/dev/null; then
  X_LANG=en x --formats | grep -E 'Install unrar|extraction only \(ouch\)'
fi
mkdir bin
printf '#!/bin/sh\nexit 1\n' > bin/unrar
chmod +x bin/unrar
PATH="$work/bin:$PATH" X_LANG=es x --formats | grep -F 'unrar detectado'
