import contextlib
import io
import shutil
import tempfile
import unittest
from pathlib import Path
from unittest import mock
from tools import profiles

class FileSet(unittest.TestCase):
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

    def test_renamed_profile(self):
        self.reference.rename(self.reference.with_name("g1-33.json"))
        code, _, err = self.run_main()
        self.assertEqual(code, 2)
        self.assertIn("missing configs/gen1/g1-32.json, unexpected configs/gen1/g1-33.json", err)
