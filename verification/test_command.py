import contextlib
import io
import shutil
import tempfile
import unittest
from pathlib import Path
from unittest import mock
from tools import profiles

class Command(unittest.TestCase):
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

    def test_all_profiles(self):
        code, out, _ = self.run_main()
        self.assertEqual(code, 0)
        self.assertEqual(len(out.splitlines()), 13)
        self.assertEqual(out.splitlines()[-1], "Validated 12 profiles")

    def test_one_profile(self):
        code, out, _ = self.run_main("g3-512")
        self.assertEqual(code, 0)
        self.assertEqual(len(out.splitlines()), 2)
        self.assertTrue(out.startswith("g3-512 Pro 512 cores"))

    def test_unknown_profile(self):
        self.assertEqual(self.run_main("g1-33")[0], 2)

    def test_missing_profile(self):
        self.reference.unlink()
        code, _, err = self.run_main()
        self.assertEqual(code, 2)
        self.assertIn("g1-32.json", err)

    def test_unexpected_nested_profile(self):
        nested = self.root / "configs/gen1/old"
        nested.mkdir()
        shutil.copy(self.reference, nested / "g1-32.json")
        self.assertEqual(self.run_main()[0], 2)
