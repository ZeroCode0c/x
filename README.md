# x

**English** · [Español](README.es.md)

[![ci](https://github.com/ZeroCode0c/x/actions/workflows/ci.yml/badge.svg)](https://github.com/ZeroCode0c/x/actions/workflows/ci.yml)
![Python 3.11+](https://img.shields.io/badge/Python-3.11%2B-blue)
![Linux](https://img.shields.io/badge/platform-Linux-lightgrey)
[![MIT](https://img.shields.io/badge/license-MIT-green)](LICENSE)

**Compress a directory or extract an archive with two arguments. The source determines the operation.**

![x](docs/img/en/demo.png)

## Install

### Linux without Nix

On x86_64 and ARM64, install Python 3.11+ with `venv` and `pip`, Git, Bash, curl, tar, gzip and GNU coreutils.

```sh
git clone https://github.com/ZeroCode0c/x.git
cd x
bash install.sh
export PATH="$HOME/.local/bin:$PATH"
x --formats
```

The installer creates a virtual environment in `~/.local/share/xarchive`, installs Rich and verifies the SHA-256 checksum of the ouch 0.8.3 download. No sudo required.

If needed, add the `export` line to your shell startup file. To update, run `git pull --ff-only && bash install.sh` from the clone. To uninstall, remove the `~/.local/bin/x` symlink and the `~/.local/share/xarchive` directory.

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

Include these entries in the Home Manager module list.

```nix
inputs.x.homeModules.default
{ programs.x.enable = true; }
```

Remove any existing x alias. Run `nix flake update x` and apply your configuration after updates.

You can also add `inputs.x.packages.${system}.default` to home.packages or environment.systemPackages.

## Archive formats

Check the active RAR backend with `x --formats`. These are the [ouch formats](https://github.com/ouch-org/ouch#supported-formats).

| Format | Create from a directory | Extract |
| --- | --- | --- |
| ZIP, 7z, TAR | Yes | Yes |
| Compressed TAR, e.g. `.tar.gz`, `.tar.xz`, `.tar.zst` | Yes | Yes |
| Single compressed file, e.g. `.gz` | Use `.tar.gz` for a directory | Yes |
| RAR, CBR | No | ouch / unrar |

For directories, append one of these suffixes to `.tar` to choose the compression method

`.gz` (gzip), `.bz` / `.bz2` (bzip2), `.bz3` (bzip3), `.xz`, `.lzma`, `.lz` (lzip), `.lz4`, `.sz` (Snappy), `.zst` (Zstandard), `.br` (Brotli).

**Extension aliases.** TAR accepts `.cbt` and the shortcuts `.tgz`, `.tbz`, `.tbz2`, `.tlz4`, `.txz`, `.tlzma`, `.tsz`, `.tzst` and `.tlz`. ZIP accepts `.cbz` and `.epub`, and 7z accepts `.cb7`. You can also chain formats, for example `x photos/ photos.tar.gz.xz`. The EPUB alias selects ZIP without validating the book structure.

**RAR and CBR extraction.** x uses unrar when installed. Otherwise it checks whether ouch can read RAR. The install.sh binary includes this feature and some Nix builds disable it.

If neither backend is available in an interactive terminal, x displays the command and asks before installing with apt-get, pacman, dnf, zypper, apk or Nix. Press Enter to cancel. If you accept and unrar becomes available, extraction continues. Package availability depends on enabled repositories. Without a terminal or a supported manager, x prints instructions.

To bundle it with x through Home Manager, allow the nonfree package `unrar` in Nixpkgs and set

```nix
programs.x.withUnrar = true;
```

## Usage

```sh
x photos/ photos.tar.gz
x photos.tar.gz output/
x photos.tar.gz copy
```

A trailing slash marks a directory. A new name without a slash renames the single root entry. When extracting into existing directories, ouch automatically accepts overwrites.

Rich shows elapsed time and Linux I/O counters for ouch. These can include repeated reads or stall during in-memory processing. With sudo or redirected stderr, ouch prints its own output. External unrar shows its own progress.

## Security

Use trusted archives and empty destinations. Avoid sudo. See [SECURITY.md](SECURITY.md).

## Languages

Choose English or Spanish at first interactive use. Skip with `--no-lang-prompt`. Try `x lang`, `x lang es`, `x lang en` or `x lang --reset`. Priority

`X_LANG` → `${XDG_CONFIG_HOME:-~/.config}/x/config.json` → `LC_ALL` → `LC_MESSAGES` → `LANG` → `en`.

## Development

Run `make check` with Nix flakes and Python. For new languages see [CONTRIBUTING.md](CONTRIBUTING.md).

## License

[MIT](LICENSE)
