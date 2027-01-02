import contextlib
import io
import shutil
import tempfile
import unittest
from pathlib import Path
from unittest import mock
from tools import profiles

class BadProfiles(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name).resolve()
        shutil.copytree(profiles.ROOT / "configs", self.root / "configs")
        self.reference = self.root / "configs/gen1/g1-32.json"

    def run_main(self, *args):
        """Run the checker on the copied configs; return exit code, stdout, stderr."""
        out, err = io.StringIO(), io.StringIO()
        with mock.patch.object(profiles, "ROOT", self.root), \
                mock.patch("sys.argv", ["profiles.py", *args]), \
                contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            try:
                profiles.main()
                code = 0
            except SystemExit as stop:
                code = stop.code
        return code, out.getvalue(), err.getvalue()

    def test_unreadable_profiles(self):
        for content in (b"{", b"[]", b"\xff\xfe"):
            with self.subTest(content=content):
                self.reference.write_bytes(content)
                code, out, err = self.run_main()
                self.assertEqual(code, 1)
                self.assertIn("configs/gen1/g1-32.json: ", err)
                self.assertNotIn("Validated", out)

    def test_every_bad_profile_is_listed(self):
        for name in ("gen1/g1-32", "gen4/g4-1536"):
            (self.root / f"configs/{name}.json").write_text("{}")
        code, _, err = self.run_main()
        self.assertEqual(code, 1)
        self.assertEqual(len(err.splitlines()), 2)
        self.assertIn("configs/gen4/g4-1536.json: ", err)
