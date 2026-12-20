import unittest
from pathlib import Path
from unittest.mock import patch

from xarchive import cli


class UnrarTests(unittest.TestCase):
    def setUp(self):
        self.tools = {"apt-get", "sudo"}
        self.enterContext(
            patch.object(cli.shutil, "which", side_effect=self.tools.__contains__)
        )
        self.enterContext(patch.object(cli.os, "geteuid", return_value=1000))
        self.stdin = self.enterContext(patch.object(cli.sys, "stdin"))
        self.enterContext(patch.object(cli.sys, "stderr"))
        self.run = self.enterContext(patch.object(cli.subprocess, "run"))
        self.stdin.readline.return_value = "s\n"

    def test_install_and_extract(self):
        self.run.side_effect = lambda *args, **kwargs: self.tools.add("unrar")
        cli.extract(Path("test.RAR"), Path("out"), [])
        self.assertEqual(
            self.run.call_args_list[0].args[0], ["sudo", "apt-get", "install", "unrar"]
        )
        self.assertEqual(self.run.call_args.args[0][:2], ["unrar", "x"])

    def test_decline(self):
        self.stdin.readline.return_value = "\n"
        with self.assertRaises(ValueError):
            cli.ensure_unrar()
        self.run.assert_not_called()

    def test_script(self):
        self.stdin.isatty.return_value = False
        with self.assertRaises(ValueError):
            cli.ensure_unrar()
        self.run.assert_not_called()
        self.stdin.readline.assert_not_called()

    def test_missing_after_nix_install(self):
        self.tools = {"nix"}
        with (
            patch.object(cli.shutil, "which", side_effect=self.tools.__contains__),
            self.assertRaises(ValueError),
        ):
            cli.ensure_unrar()
        self.assertIn("nixpkgs#unrar", self.run.call_args.args[0])

    def test_available(self):
        self.tools.add("unrar")
        cli.ensure_unrar()
        self.run.assert_not_called()
        self.stdin.readline.assert_not_called()

    def test_builtin_cbr(self):
        self.tools.add("ouch")
        self.run.return_value.returncode = 0
        with patch.object(cli, "run_ouch") as extract:
            cli.extract(Path("comic.cbr"), Path("out"), [])
            extract.assert_called_once_with(
                ["decompress", Path("comic.cbr"), "--dir", Path("out")], []
            )
        self.stdin.readline.assert_not_called()
