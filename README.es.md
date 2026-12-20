# x

[English](README.md) · **Español**

[![ci](https://github.com/ZeroCode0c/x/actions/workflows/ci.yml/badge.svg)](https://github.com/ZeroCode0c/x/actions/workflows/ci.yml)
![Python 3.11+](https://img.shields.io/badge/Python-3.11%2B-blue)
![Linux](https://img.shields.io/badge/platform-Linux-lightgrey)
[![MIT](https://img.shields.io/badge/license-MIT-green)](LICENSE)

**Comprime una carpeta o extrae un archivo con dos argumentos. El origen determina la operación.**

![x](docs/img/es/demo.png)

## Instalación

### Linux sin Nix

Para x86_64 y ARM64 necesitas Python 3.11 o posterior con `venv` y `pip`, Git, Bash, curl, tar, gzip y GNU coreutils.

```sh
git clone https://github.com/ZeroCode0c/x.git
cd x
bash install.sh
export PATH="$HOME/.local/bin:$PATH"
x --formats
```

El instalador crea un entorno virtual en `~/.local/share/xarchive`, instala Rich y descarga ouch 0.8.3 con verificación SHA-256. No necesita sudo.

Si hace falta, añade la línea `export` al archivo de inicio de tu shell. Para actualizar, ejecuta `git pull --ff-only && bash install.sh` desde el clon. Para desinstalar, elimina el enlace `~/.local/bin/x` y la carpeta `~/.local/share/xarchive`.

### Nix

```sh
nix run github:ZeroCode0c/x -- --help
nix profile install github:ZeroCode0c/x
```

### Home Manager

```nix
inputs.x = {
  url = "github:ZeroCode0c/x";
  inputs.nixpkgs.follows = "nixpkgs";
};
```

Incluye estos elementos en la lista de módulos de Home Manager.

```nix
inputs.x.homeModules.default
{ programs.x.enable = true; }
```

Retira cualquier alias anterior de x. Tras nuevos commits en el clon, ejecuta `nix flake update x` en el repositorio del sistema y aplica tu configuración.

También puedes instalar directamente `inputs.x.packages.${system}.default` en home.packages o environment.systemPackages.

## Formatos compatibles

Consulta el motor RAR disponible con `x --formats`. Estos son los [formatos de ouch](https://github.com/ouch-org/ouch#supported-formats).

| Formato | Crear desde una carpeta | Extraer |
| --- | --- | --- |
| ZIP, 7z, TAR | Sí | Sí |
| TAR comprimido, por ejemplo `.tar.gz`, `.tar.xz`, `.tar.zst` | Sí | Sí |
| Archivo individual comprimido, por ejemplo `.gz` | Usa `.tar.gz` para una carpeta | Sí |
| RAR, CBR | No | ouch / unrar |

Para comprimir carpetas, añade a `.tar` uno de estos sufijos según el método de compresión

`.gz` (gzip), `.bz` / `.bz2` (bzip2), `.bz3` (bzip3), `.xz`, `.lzma`, `.lz` (lzip), `.lz4`, `.sz` (Snappy), `.zst` (Zstandard), `.br` (Brotli).

**Alias de extensiones.** TAR admite `.cbt` y los atajos `.tgz`, `.tbz`, `.tbz2`, `.tlz4`, `.txz`, `.tlzma`, `.tsz`, `.tzst` y `.tlz`. ZIP admite `.cbz` y `.epub`, y 7z admite `.cb7`. También puedes encadenar formatos, por ejemplo `x fotos/ fotos.tar.gz.xz`. El alias EPUB solo selecciona ZIP, sin validar la estructura del libro.

**Extracción de RAR y CBR.** x usa unrar si está instalado. Si falta, comprueba si ouch puede leer RAR. El binario de install.sh incluye este soporte y algunas compilaciones de Nix lo desactivan.

Si faltan ambas opciones en una terminal interactiva, x muestra el comando y pide permiso para instalarlo con apt-get, pacman, dnf, zypper, apk o Nix. Pulsa Enter para cancelar. Si aceptas y unrar queda disponible, la extracción continúa. La instalación depende de los repositorios habilitados. Sin terminal o sin gestor compatible, x muestra instrucciones.

Para incluirlo con x mediante Home Manager, permite el paquete no libre `unrar` en Nixpkgs y activa esta opción.

```nix
programs.x.withUnrar = true;
```

## Uso

```sh
x fotos/ fotos.tar.gz
x fotos.tar.gz salida/
x fotos.tar.gz copia
```

Una barra final indica un directorio. Un nombre nuevo sin barra renombra el único elemento raíz. Al extraer en directorios existentes, ouch acepta sobrescrituras automáticamente.

Rich muestra tiempo y contadores de E/S del proceso ouch en Linux. Pueden incluir relecturas o detenerse durante el procesamiento en memoria. Con sudo o stderr redirigido se conserva la salida de ouch. Cuando se usa unrar, muestra su propio progreso.

## Seguridad

Usa archivos de confianza y destinos vacíos. Evita sudo. Consulta [SECURITY.md](SECURITY.md).

## Idiomas

Elige inglés o español en la primera ejecución interactiva. Omite la pregunta con `--no-lang-prompt`. Prueba `x lang`, `x lang es`, `x lang en` o `x lang --reset`. Prioridad

`X_LANG` → `${XDG_CONFIG_HOME:-~/.config}/x/config.json` → `LC_ALL` → `LC_MESSAGES` → `LANG` → `en`.

## Desarrollo

Ejecuta `make check` con Nix flakes y Python. Para añadir idiomas consulta [CONTRIBUTING.md](CONTRIBUTING.md).

## Licencia

[MIT](LICENSE)
