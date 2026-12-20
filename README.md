# x

**English** · [Español](README.es.md)

[![ci](https://github.com/ZeroCode0c/x/actions/workflows/ci.yml/badge.svg)](https://github.com/ZeroCode0c/x/actions/workflows/ci.yml)
![Python 3.11+](https://img.shields.io/badge/Python-3.11%2B-blue)
![Linux](https://img.shields.io/badge/platform-Linux-lightgrey)
[![MIT](https://img.shields.io/badge/license-MIT-green)](LICENSE)

**Compress a directory or extract an archive with two arguments. The source determines the operation.**

![x](docs/img/en/demo.png)

## Install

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

For RAR extraction enable `programs.x.withUnrar = true;` and allow unrar in Nixpkgs. Remove any existing x alias. Run `nix flake update x` and apply your configuration after updates.

You can also add `inputs.x.packages.${system}.default` to home.packages or environment.systemPackages.

## Usage

```sh
x photos/ photos.tar.gz
x photos.tar.gz output/
x photos.tar.gz copy
```

A trailing slash marks a directory. A new name without a slash renames the single root entry. When extracting into existing directories, ouch automatically accepts overwrites.

Rich shows elapsed time and Linux I/O counters for ouch. These can include repeated reads or stall during in-memory processing. With sudo or redirected stderr, ouch prints its own output. RAR uses unrar progress.

## Security

Use trusted archives and empty destinations. Avoid sudo. See [SECURITY.md](SECURITY.md).

## Languages

Choose English or Spanish at first interactive use. Skip with `--no-lang-prompt`. Try `x lang`, `x lang es`, `x lang en` or `x lang --reset`. Priority

`X_LANG` → `${XDG_CONFIG_HOME:-~/.config}/x/config.json` → `LC_ALL` → `LC_MESSAGES` → `LANG` → `en`.

## Development

Run `make check` with Nix flakes and Python. For new languages see [CONTRIBUTING.md](CONTRIBUTING.md).

## License

[MIT](LICENSE)
