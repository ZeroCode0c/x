import argparse
import os
import shlex
import shutil
import subprocess
import sys
from pathlib import Path
from tempfile import TemporaryDirectory
from time import monotonic

from rich.console import Console
from rich.filesize import decimal

from .messages import select, t


def confirm(question):
    print(f"{question} {t('confirm.keys')} ", end="", file=sys.stderr, flush=True)
    if sys.stdin.readline().strip().lower() not in {"y", "yes", "s", "sí", "si"}:
        raise ValueError(t("error.cancel"))


def progress(pid, start):
    elapsed = monotonic() - start
    try:
        data = dict(
            line.split() for line in Path(f"/proc/{pid}/io").read_text().splitlines()
        )
        read = decimal(int(data["rchar:"]))
        written = decimal(int(data["wchar:"]))
    except (OSError, KeyError, ValueError):
        return f"{elapsed:.0f} s"
    return t("progress.io", elapsed=elapsed, read=read, written=written)


def run_ouch(args, prefix):
    console = Console(stderr=True)
    command = [*prefix, "ouch", "-y"]
    if prefix or not console.is_terminal:
        subprocess.run(command + args, check=True)
        return

    label = t("progress.compress") if args[0] == "compress" else t("progress.extract")
    start = monotonic()
    with (
        console.status(label) as status,
        subprocess.Popen(command + ["-q", *args]) as proc,
    ):
        try:
            while proc.poll() is None:
                status.update(f"{label} · {progress(proc.pid, start)}")
                try:
                    proc.wait(timeout=0.5)
                except subprocess.TimeoutExpired:
                    continue
        except KeyboardInterrupt:
            if proc.poll() is None:
                proc.terminate()
            raise
        if proc.returncode:
            raise subprocess.CalledProcessError(proc.returncode, proc.args)


def ensure_unrar():
    if shutil.which("unrar"):
        return
    if not (sys.stdin.isatty() and sys.stderr.isatty()):
        raise ValueError(t("error.rar"))

    managers = [
        ("apt-get", "install", "unrar"),
        ("pacman", "-S", "unrar"),
        ("dnf", "install", "unrar"),
        ("zypper", "install", "unrar"),
        ("apk", "add", "unrar"),
    ]
    command = next((list(args) for args in managers if shutil.which(args[0])), None)
    if command:
        if os.geteuid() != 0:
            if not shutil.which("sudo"):
                raise ValueError(t("error.rar"))
            command.insert(0, "sudo")
    elif shutil.which("nix"):
        command = [
            "env",
            "NIXPKGS_ALLOW_UNFREE=1",
            "nix",
            "profile",
            "install",
            "--impure",
            "nixpkgs#unrar",
        ]
    else:
        raise ValueError(t("error.rar"))

    confirm(t("confirm.unrar", command=shlex.join(command)))
    subprocess.run(command, check=True)
    if not shutil.which("unrar"):
        raise ValueError(t("error.rar"))


def rar_backend():
    if shutil.which("unrar"):
        return "unrar"
    # RAR appears in ouch --help even when compiled without the unrar feature.
    if shutil.which("ouch"):
        with TemporaryDirectory() as folder:
            probe = Path(folder) / "empty.rar"
            # Empty RAR 4 archive with main and end headers.
            probe.write_bytes(
                bytes.fromhex("526172211a0700cf907300000d0000000000000004b07b00000700")
            )
            result = subprocess.run(
                ["ouch", "list", probe],
                check=False,
                stdin=subprocess.DEVNULL,
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
            )
            if result.returncode == 0:
                return "ouch"
    return None


def extract(src, dest, prefix):
    if src.suffix.lower() in {".rar", ".cbr"} and rar_backend() != "ouch":
        ensure_unrar()
        subprocess.run([*prefix, "mkdir", "-p", "--", dest], check=True)
        subprocess.run([*prefix, "unrar", "x", "--", src, str(dest) + "/"], check=True)
    else:
        run_ouch(["decompress", src, "--dir", dest], prefix)


def archive(source, destination):
    src = Path(source).absolute()
    dst = Path(destination).absolute()
    compress = src.is_dir()
    if not compress and not src.is_file():
        raise ValueError(t("error.source", src=src))
    directory = destination.endswith("/") or dst.is_dir()
    if compress and directory:
        raise ValueError(t("error.extension"))
    if dst.exists() and src.samefile(dst):
        raise ValueError(t("error.same"))
    if not directory and (dst.exists() or dst.is_symlink()):
        confirm(t("confirm.replace", dst=dst))

    parent = next(p for p in (dst, *dst.parents) if p.exists())
    prefix = []
    if not os.access(src, os.R_OK) or not os.access(parent, os.W_OK):
        confirm(t("confirm.sudo"))
        prefix = ["sudo"]

    if compress:
        run_ouch(["compress", src, dst], prefix)
    elif directory:
        extract(src, dst, prefix)
    else:
        with TemporaryDirectory() as temp:
            extract(src, Path(temp), prefix)
            entries = list(Path(temp).iterdir())
            if len(entries) != 1:
                raise ValueError(t("error.root"))
            if prefix:
                subprocess.run([*prefix, "mkdir", "-p", "--", dst.parent], check=True)
                subprocess.run([*prefix, "mv", "-T", "--", entries[0], dst], check=True)
            else:
                dst.parent.mkdir(parents=True, exist_ok=True)
                shutil.move(entries[0], dst)
    print(t("done.compress") if compress else t("done.extract"))


def main():
    try:
        argv = sys.argv[1:]
        if select(argv):
            return 0
        if argv in (["--formats"], ["--no-lang-prompt", "--formats"]):
            print(t("formats.ouch"))
            print(t("formats.tar"))
            print(t("formats.aliases"))
            backend = rar_backend()
            if backend == "ouch":
                print(t("formats.builtin"))
            else:
                print(t("formats.rar") if backend else t("error.rar"))
            return 0
        usage = f"{t('help.usage')}: x [--no-lang-prompt] {t('help.args')}\n     x lang [en|es|--reset]"
        parser = argparse.ArgumentParser(prog="x", add_help=False, allow_abbrev=False)
        parser.add_argument("--no-lang-prompt", action="store_true")
        parser.add_argument("-h", "--help", action="store_true")
        parser.add_argument("paths", nargs="*")
        args, unknown = parser.parse_known_args(argv)
        if args.help or unknown or len(args.paths) != 2:
            print(
                usage,
                t("help.summary"),
                t("help.tip"),
                t("help.formats"),
                sep="\n",
                file=sys.stdout if args.help else sys.stderr,
            )
            return 0 if args.help else 2
        archive(*args.paths)
    except KeyboardInterrupt:
        return 130
    except subprocess.CalledProcessError as error:
        return error.returncode if error.returncode > 0 else 128 - error.returncode
    except (OSError, ValueError) as error:
        print(f"x: {error}", file=sys.stderr)
        return 1
    return 0
