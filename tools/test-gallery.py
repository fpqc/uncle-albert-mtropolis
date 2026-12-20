"""Small gallery-controller regressions using only synthetic observations."""
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace

from gallery_regression import Gallery, direction, heading
from windows_player import PRIVATE


class Steering(unittest.TestCase):
    def test_grid_edges(self):
        self.assertEqual(direction(15, 16, set()), 1)
        self.assertEqual(direction(15, 1, set()), -14)
        self.assertIsNone(direction(13, 14, {12, 27}))
        self.assertIsNone(direction(0, 14, {1, 14}))
        self.assertEqual(direction(10, 10, set()), 0)

    def test_heading(self):
        self.assertEqual(heading([(50, 30), (51, 32), (52, 39)]), 14)
        self.assertEqual(heading([(100, 95), (93, 95)]), -1)
        self.assertEqual(heading([(10, 10)]), 0)

    def test_deflection(self):
        # First stone was aimed at 15. It actually stopped at 16.
        before = b"COORD abc 64 32 25 25 1 boule1\nCOORD def 32 32 25 25 1 boule1\n"
        after = b"COORD abc 32 32 25 25 1 boule1\n"
        PRIVATE.mkdir(exist_ok=True)
        with tempfile.TemporaryDirectory(dir=PRIVATE) as folder:
            log = Path(folder) / "sample.log"
            log.write_bytes(before + after)
            controller = Gallery.__new__(Gallery)
            controller.p = SimpleNamespace(log=log)
            controller.start = 0
            controller.origin = (0, 0)
            controller.goals = [("abc", 15), ("def", 16)]
            controller.fixed = set()
            controller.locked("abc", len(before))
            self.assertEqual(controller.fixed, {"abc"})
            self.assertEqual(controller.goals, [("abc", 16), ("def", 15)])


if __name__ == "__main__":
    unittest.main()
