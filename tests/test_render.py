from pathlib import Path
import sys
import unittest

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "legendary-backgrounds/scripts"))
from lbg_core import text_contrast


class ContrastChecks(unittest.TestCase):
    def test_small_hotspot_in_copy_zone_requires_scrim(self):
        img = np.zeros((100, 100, 3), dtype=np.float32)
        img[40, 40] = 1
        self.assertTrue(text_contrast(img, [0, 0, 1, 1])["needs_scrim"])
        self.assertFalse(text_contrast(img, [0.5, 0, 1, 1])["needs_scrim"])

    def test_light_background_uses_actual_dark_foreground(self):
        result = text_contrast(np.ones((2, 2, 3)), [0, 0, 1, 1])
        self.assertEqual(result["text_color"], "#0a0a0a")
        self.assertAlmostEqual(result["text_contrast_worst_case"], 19.8, places=1)
