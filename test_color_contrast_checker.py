import unittest
from color_contrast_checker import contrast_ratio, parse_hex, suggest_fix, verdicts

class TestContrast(unittest.TestCase):
    def test_black_on_white_is_21(self):
        self.assertAlmostEqual(contrast_ratio((0,0,0), (255,255,255)), 21.0, places=1)
    def test_same_color_is_1(self):
        self.assertAlmostEqual(contrast_ratio((128,128,128), (128,128,128)), 1.0)
    def test_parse_short_hex(self):
        self.assertEqual(parse_hex("#f80"), (255, 136, 0))
    def test_verdicts_and_fix(self):
        ratio = contrast_ratio(parse_hex("#999999"), parse_hex("#ffffff"))
        self.assertFalse(verdicts(ratio)["AA normal"])
        fix = suggest_fix(parse_hex("#999999"), parse_hex("#ffffff"))
        self.assertGreaterEqual(contrast_ratio(fix, (255,255,255)), 4.5)

if __name__ == "__main__":
    unittest.main()
