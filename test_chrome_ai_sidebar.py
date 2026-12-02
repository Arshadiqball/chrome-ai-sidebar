import unittest
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
import chrome_ai_sidebar as m
class T(unittest.TestCase):
    def test_keeps_match(self):
        text = m.summarize("Refunds take five days. Shipping is free.", "How long are refunds?")
        self.assertIn("Refunds", text)
        self.assertNotIn("Shipping", text)
    def test_miss(self):
        with self.assertRaises(LookupError):
            m.summarize("Shipping is free.", "refund policy details")
    def test_blank(self):
        with self.assertRaises(ValueError):
            m.summarize(" ", "refund policy")
