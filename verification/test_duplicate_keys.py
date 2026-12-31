import contextlib
import io
import json
import shutil
import tempfile
import unittest
from pathlib import Path
from unittest import mock
from tools import profiles

class DuplicateKeys(unittest.TestCase):
    def test_checker_rejects_duplicate_core_class(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            shutil.copytree(profiles.ROOT / "configs", root / "configs")
            path = root / "configs/gen1/g1-32.json"
            text = path.read_text().replace('"cpu": 4', '"cpu": 400, "cpu": 4')
            self.assertEqual(json.loads(text)["cores"]["cpu"], 4)
            path.write_text(text)
            with mock.patch.object(profiles, "ROOT", root), \
                    mock.patch("sys.argv", ["profiles.py", "g1-32"]), \
                    contextlib.redirect_stderr(io.StringIO()), \
                    self.assertRaises((ValueError, SystemExit)):
                profiles.main()
