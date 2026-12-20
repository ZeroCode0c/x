import json
import os
import sys
from pathlib import Path
from tempfile import NamedTemporaryFile

catalogs = {
    p.stem: json.loads(p.read_text(encoding="utf8"))
    for p in Path(__file__).with_name("i18n").glob("*.json")
}
language = "en"


def t(key, **values):
    return catalogs[language].get(key, catalogs["en"][key]).format(**values)


def match(tag):
    code = str(tag).lower().split(".")[0].replace("-", "_").split("_")[0]
    return code if code in catalogs else None


def select(argv):
    global language
    path = (
        Path(os.getenv("XDG_CONFIG_HOME") or Path.home() / ".config") / "x/config.json"
    )
    try:
        data = json.loads(path.read_text(encoding="utf8"))
    except (OSError, ValueError):
        data = {}
    saved = match(data.get("lang")) if isinstance(data, dict) else None
    override = match(os.getenv("X_LANG"))
    system = os.getenv("LC_ALL") or os.getenv("LC_MESSAGES") or os.getenv("LANG")
    language = override or saved or match(system) or "en"
    if argv == ["lang"]:
        print(language)
        return True
    if (
        len(argv) == 2
        and argv[0] == "lang"
        and (argv[1] in catalogs or argv[1] == "--reset")
    ):
        if argv[1] == "--reset":
            path.unlink(missing_ok=True)
            return True
        language = argv[1]
    elif (
        not (
            override
            or saved
            or "--no-lang-prompt" in argv
            or "-h" in argv
            or "--help" in argv
            or "--formats" in argv
        )
        and sys.stdin.isatty()
        and sys.stderr.isatty()
    ):
        options = ", ".join(
            f"{c} ({d['_meta.name']})" for c, d in sorted(catalogs.items())
        )
        print(
            t("lang.prompt", options=options, code=language),
            file=sys.stderr,
            end=" ",
            flush=True,
        )
        choice = sys.stdin.readline().strip()
        if choice and choice not in catalogs:
            raise ValueError(t("lang.invalid"))
        language = choice or language
    else:
        return False
    path.parent.mkdir(parents=True, exist_ok=True)
    with NamedTemporaryFile("w", dir=path.parent, delete=False) as tmp:
        json.dump({"lang": language}, tmp)
    os.replace(tmp.name, path)
    print(t("lang.saved", code=language), file=sys.stderr)
    return argv[0:1] == ["lang"] and len(argv) == 2 and argv[1] in catalogs
