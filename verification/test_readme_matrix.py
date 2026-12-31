import json
import re
import unittest
from tools.profiles import ROOT

ROW = re.compile(r"^\| \[(g\d-\d+)\]\((configs/[^)]+)\) \| (\w+) \| (\d+) \| (\d+) \| (\d+) \| (\d+) \| \*\*(\d+)\*\* \|$", re.M)

class ReadmeMatrix(unittest.TestCase):
    def test_matrix_matches_profiles(self):
        documented = {}
        for name, path, tier, *counts in ROW.findall((ROOT / "README.md").read_text(encoding="utf-8")):
            documented[path] = (name, tier, *map(int, counts))
        actual = {}
        for path in (ROOT / "configs").rglob("*.json"):
            data = json.loads(path.read_text(encoding="utf-8"))
            cores = data["cores"]
            actual[path.relative_to(ROOT).as_posix()] = (
                data["id"], data["tier"], cores["cpu"], cores["rt"], cores["dsp"], cores["ai"], sum(cores.values()))
        self.assertEqual(documented, actual)
