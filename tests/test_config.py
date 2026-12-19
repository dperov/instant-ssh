import tempfile
import unittest
from pathlib import Path
from instant_ssh.config import hosts

class ConfigTests(unittest.TestCase):
    def test_literal_aliases(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "config"
            p.write_text("Host one two *.example !blocked -bad\nHost=three\n")
            self.assertEqual(hosts(p), ["one", "three", "two"])
