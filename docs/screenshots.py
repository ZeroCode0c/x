import os
import subprocess
from html import escape
from pathlib import Path
from tempfile import TemporaryDirectory

binary = Path("result/bin/x").absolute()
for code, name in (("en", "photos"), ("es", "fotos")):
    output = Path("docs/img", code, "demo.png").absolute()
    output.parent.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory() as temp:
        work = Path(temp)
        env = {
            "PATH": os.environ["PATH"],
            "HOME": temp,
            "XDG_CONFIG_HOME": temp,
            "XDG_CACHE_HOME": temp,
            "XDG_DATA_HOME": temp,
            "X_LANG": code,
        }
        (work / name).mkdir()
        (work / name / "01.txt").write_text("demo")
        lines = []
        for args in (["--help"], [name, name + ".zip"], [name + ".zip", name + "-2"]):
            result = subprocess.run(
                [binary, *args],
                cwd=temp,
                env=env,
                stdin=subprocess.DEVNULL,
                capture_output=True,
                text=True,
                check=True,
            )
            lines.append(
                "<b>$ x "
                + escape(" ".join(args))
                + "</b>\n"
                + escape(result.stdout.strip())
            )
        html = work / "demo.html"
        html.write_text(
            '<meta charset="utf-8"><style>body{background:#151922;color:#e1e6ef;margin:24px;font:16px/1.5 monospace;white-space:pre}b{color:#69e3bb}</style>'
            + "\n\n".join(lines)
        )
        subprocess.run(
            [
                "chromium",
                "--headless",
                "--ozone-platform=headless",
                "--no-first-run",
                "--password-store=basic",
                "--disable-dev-shm-usage",
                "--disable-gpu",
                "--disable-background-networking",
                "--user-data-dir=" + temp + "/browser",
                "--force-device-scale-factor=2",
                "--window-size=850,330",
                "--screenshot=" + str(output),
                html.as_uri(),
            ],
            env=env,
            cwd=temp,
            check=True,
        )
