# x

[English](README.md) · **Español**

[![ci](https://github.com/ZeroCode0c/x/actions/workflows/ci.yml/badge.svg)](https://github.com/ZeroCode0c/x/actions/workflows/ci.yml)
![Python 3.11+](https://img.shields.io/badge/Python-3.11%2B-blue)
![Linux](https://img.shields.io/badge/platform-Linux-lightgrey)
[![MIT](https://img.shields.io/badge/license-MIT-green)](LICENSE)

**Comprime una carpeta o extrae un archivo con dos argumentos. El origen determina la operación.**

![x](docs/img/es/demo.png)

## Instalación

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

Ejecuta `x --formats` para comprobar si x encuentra `unrar` en tu equipo. El paquete Nix predeterminado incluye [ouch](https://github.com/ouch-org/ouch). No instala unrar.

| Formato | Crear desde una carpeta | Extraer |
| --- | --- | --- |
| ZIP, 7z, TAR | Sí | Sí |
| TAR comprimido, por ejemplo `.tar.gz`, `.tar.xz`, `.tar.zst` | Sí | Sí |
| Archivo individual comprimido, por ejemplo `.gz` | Usa `.tar.gz` para una carpeta | Sí |
| RAR | No | Requiere unrar |

Para comprimir carpetas, añade a `.tar` uno de estos sufijos según el método de compresión

`.gz` (gzip), `.bz2` (bzip2), `.bz3` (bzip3), `.xz`, `.lzma`, `.lz` (lzip), `.lz4`, `.sz` (Snappy), `.zst` (Zstandard), `.br` (Brotli).

**Extracción de RAR.** Al ejecutar `x copia.rar salida/`, x usa automáticamente unrar si está en tu PATH. Para incluirlo con x mediante Home Manager, permite el paquete no libre `unrar` en Nixpkgs y activa esta opción.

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

Rich muestra tiempo y contadores de E/S del proceso ouch en Linux. Pueden incluir relecturas o detenerse durante el procesamiento en memoria. Con sudo o stderr redirigido se conserva la salida de ouch. RAR utiliza el progreso de unrar.

## Seguridad

Usa archivos de confianza y destinos vacíos. Evita sudo. Consulta [SECURITY.md](SECURITY.md).

## Idiomas

Elige inglés o español en la primera ejecución interactiva. Omite la pregunta con `--no-lang-prompt`. Prueba `x lang`, `x lang es`, `x lang en` o `x lang --reset`. Prioridad

`X_LANG` → `${XDG_CONFIG_HOME:-~/.config}/x/config.json` → `LC_ALL` → `LC_MESSAGES` → `LANG` → `en`.

## Desarrollo

Ejecuta `make check` con Nix flakes y Python. Para añadir idiomas consulta [CONTRIBUTING.md](CONTRIBUTING.md).

## Licencia

[MIT](LICENSE)
