import contextlib
import io
import unittest
from unittest import mock
from tools import profiles

class UnknownProfile(unittest.TestCase):
    def test_message_names_argument_and_choices(self):
        err = io.StringIO()
        with mock.patch("sys.argv", ["profiles.py", "g1-33"]), \
                contextlib.redirect_stderr(err), self.assertRaises(SystemExit) as stop:
            profiles.main()
        self.assertEqual(stop.exception.code, 2)
        for name in ("g1-33", "g1-32", "g4-1536"):
            self.assertIn(name, err.getvalue())
