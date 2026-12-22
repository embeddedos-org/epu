import json
import unittest
from tools.profiles import ROOT, validate

class Profiles(unittest.TestCase):
    def setUp(self):
        self.data = json.loads((ROOT / "configs/gen1/g1-32.json").read_text())

    def check(self):
        return validate(self.data, "g1-32", "Core", 32)

    def test_reference(self):
        self.assertEqual(self.check(), dict(cpu=1,rt=1,dsp=2,ai=2))

    def test_wrong_total(self):
        self.data["cores"]["ai"] += 8
        with self.assertRaises(ValueError):
            self.check()

    def test_unknown_field(self):
        self.data["revison"] = "R0.1"
        with self.assertRaisesRegex(ValueError, "revison"):
            self.check()

    def test_partial_tile_with_correct_total(self):
        self.data["cores"].update(cpu=5, rt=3)
        with self.assertRaises(ValueError):
            self.check()

    def test_wrong_generation(self):
        self.data["id"] = "g2-32"
        with self.assertRaises(ValueError):
            self.check()
