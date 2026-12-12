# Created and owned by Shoukhin.
import unittest,json,copy,tempfile
from pathlib import Path
from unittest.mock import patch
from core import run
E=json.loads(Path(__file__).with_name("example.json").read_text())
class Tests(unittest.TestCase):
    def test_total(self):
        self.assertEqual(run(E)["durationInFrames"],150)
    def test_offset(self):
        self.assertEqual(run(E)["cards"][1]["from"],60)
    def test_color(self):
        d=copy.deepcopy(E);d["cards"][0]["color"]="url(bad)";self.assertRaises(ValueError,run,d)
    def test_fps(self):
        self.assertRaises(ValueError,run,dict(E,fps=0))
    def test_empty(self):
        self.assertRaises(ValueError,run,dict(E,cards=[]))
    def test_dimensions(self):
        self.assertRaises(ValueError,run,dict(E,width=8000))
