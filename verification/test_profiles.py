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

    def test_messages_show_the_count(self):
        self.data["cores"]["ai"] = 24
        with self.assertRaisesRegex(ValueError, "expected 32 cores, found 40"):
            self.check()
        self.data["cores"]["ai"] = 12
        with self.assertRaisesRegex(ValueError, "12 is not a positive multiple of 8"):
            self.check()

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

    def test_invalid_core_classes(self):
        cores = self.data["cores"]
        for value in (None, [], {**cores, "gpu": 4}, {k: cores[k] for k in ("cpu", "rt", "dsp")}):
            with self.subTest(cores=value), self.assertRaisesRegex(ValueError, "core classes"):
                validate({**self.data, "cores": value}, "g1-32", "Core", 32)

    def test_invalid_count(self):
        for value in (0, -4, 4.0, "4", True, None):
            cores = {**self.data["cores"], "cpu": value}
            with self.subTest(cpu=value), self.assertRaisesRegex(ValueError, "cpu tile allocation"):
                validate({**self.data, "cores": cores}, "g1-32", "Core", 32)

    def test_wrong_generation(self):
        self.data["id"] = "g2-32"
        with self.assertRaises(ValueError):
            self.check()

    def test_wrong_revision_or_status(self):
        for key, value in (("revision", "R9.9"), ("status", "silicon-proven")):
            with self.subTest(key=key), self.assertRaises(ValueError):
                validate({**self.data, key: value}, "g1-32", "Core", 32)
