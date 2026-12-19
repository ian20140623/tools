"""Exercise the templates with fixed synthetic inputs only."""
from pathlib import Path
import runpy
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

build = runpy.run_path(str(Path(__file__).with_name("build.py")))
FIXTURE = dict(HOST="example-machine", DISPLAY_HOST="EXAMPLE", AREA="Example",
               BOT="fake-bot", WORKTREE="folder:fake", HOME="fake-home", FAKE_BOT="Example bot",
               CHAT1="fake-a", TITLE1="Alpha", MARKER1="EXAMPLE-A",
               CHAT2="fake-b", TITLE2="Beta", MARKER2="EXAMPLE-B",
               CHAT3="fake-c", TITLE3="Gamma", MARKER3="EXAMPLE-C")
VERSION = "v0.0.0"


class Build(unittest.TestCase):
    def test_missing_or_unknown_settings(self):
        with tempfile.TemporaryDirectory() as tmp, patch.object(subprocess, "check_output") as host:
            config = Path(tmp) / "settings.json"
            for data in (None, b"", b"{}", b'{"HOST":"example-machine"}'):
                if data is not None:
                    config.write_bytes(data)
                    config.chmod(0o600)
                with self.assertRaises(ValueError):
                    build["reconstruct"](config)
            host.assert_not_called()
            self.assertFalse(list(Path(tmp).glob("rebuild-*")))

    def test_suites(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            env = dict(PATH=str(Path(sys.executable).parent) + ":/usr/bin:/bin",
                       HOME=tmp, ORCA_CLI_COMMAND="/usr/bin/false")
            # Mock the release manager's host query only inside this disposable tree.
            # The app's host check is exercised by test_offline's subprocess mock.
            probe = b'["/usr/sbin/scutil", "--get", "LocalHostName"]'
            fake = b'[sys.executable, "-I", "-c", "print(\'example-machine\')"]'
            files = build["render"](FIXTURE, VERSION)
            self.assertEqual(files["release.py"].count(probe), 1)
            files["release.py"] = files["release.py"].replace(probe, fake)
            (root / VERSION).mkdir()
            for name, data in files.items():
                (root / name).write_bytes(data)
            app = root / VERSION / "tab-recall"
            app.chmod(0o700)
            (root / "tab-recall").symlink_to(app)
            for suite in ("test_offline.py", "test_release.py"):
                subprocess.run([sys.executable, "-I", "-B", suite], check=True, cwd=root,
                               env=env, timeout=180)


if __name__ == "__main__":
    unittest.main()
