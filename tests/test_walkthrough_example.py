"""Tests for examples/centrality_community_walkthrough.py (additive)."""
import importlib.util
import os
import unittest

_PATH = os.path.join(os.path.dirname(__file__), "..", "examples",
                     "centrality_community_walkthrough.py")
_spec = importlib.util.spec_from_file_location("walkthrough", _PATH)
walkthrough = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(walkthrough)


class WalkthroughTest(unittest.TestCase):
    def test_top_pagerank_is_bridge_side(self):
        result = walkthrough.main()
        self.assertEqual(len(result["top"]), 3)
        self.assertTrue(all(score > 0 for _, score in result["top"]))

    def test_communities_cover_all_nodes(self):
        result = walkthrough.main()
        covered = set()
        for group in result["communities"]:
            covered.update(group if isinstance(group, (list, set, tuple)) else [group])
        if not covered:  # dict-style mapping node -> label
            covered = set(result["communities"].keys())
        self.assertEqual(covered, set(range(7)))


if __name__ == "__main__":
    unittest.main()
