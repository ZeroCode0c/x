# Contributing

Open issues and pull requests in English or Spanish. Use Linux with Nix flakes, Make and Python 3.11+. Run `make check` and test changes in a temporary directory with a temporary XDG_CONFIG_HOME. Add a regression test for each fix. Run `ruff format .` and `ruff check .`.

Add messages to every JSON catalog in src/xarchive/i18n. To add a language, copy en.json, translate values, preserve placeholders and update the usage line. Run `make screenshots` with Chromium installed for UI changes. Update both READMEs and CHANGELOG.md. Use Conventional Commits. Maintainers move unreleased entries to a dated section before tagging vX.Y.Z.

For a Linux test without Nix, run `bash install.sh` with a temporary HOME, prepend its `.local/bin` to PATH and run `bash tests/roundtrip.sh`.
