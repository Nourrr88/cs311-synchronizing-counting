import itertools
import re
import unittest
from unittest.mock import patch
import demo

class TestCounting(unittest.TestCase):
    def test_trace(self):
        self.assertEqual(demo.ordinary_after_a({1, 3}).r, {2, 4})
        self.assertEqual(demo.ordinary_after_a({1, 3}).s, {1, 3})
        branch = demo.shared_after_a({1, 3})
        self.assertEqual(branch.physical, {1, 3})
        self.assertTrue(branch.r_pending)
        self.assertEqual(branch.r_view, {2, 4})
        self.assertEqual(demo.run_shared({1, 3}), {2, 4})

    def test_empty_and_singleton(self):
        self.assertEqual(demo.run_shared(set()), set())
        self.assertEqual(demo.run_shared({0}), {1})

    def test_equal_results_for_all_32_subsets(self):
        for size in range(6):
            for initial in itertools.combinations(range(5), size):
                with self.subTest(initial=initial):
                    self.assertEqual(demo.run_ordinary(initial), demo.run_shared(initial))

    def test_increment_calls(self):
        with patch.object(demo, "increment", wraps=demo.increment) as inc:
            demo.run_ordinary({1, 3})
            self.assertEqual(inc.call_count, 2)
            inc.reset_mock()
            demo.run_shared({1, 3})
            self.assertEqual(inc.call_count, 1)

    def test_reject_bad_counts(self):
        with self.assertRaises(ValueError):
            demo.run_shared([-1])

    def test_literal_boundaries(self):
        for k in range(8):
            self.assertEqual(demo.block_match("ab" * k, ["ab"], 2, 5), 2 <= k <= 5)
        self.assertFalse(demo.block_match("aba", ["ab"], 2, 5))
        self.assertFalse(demo.block_match("aabb", ["ab"], 2, 5))

    def test_alternation_against_python_re(self):
        pattern = re.compile(r"(?:ab|ba){3,5}")
        for length in range(13):
            for letters in itertools.product("ab", repeat=length):
                text = "".join(letters)
                self.assertEqual(demo.block_match(text, ["ab", "ba"], 3, 5),
                                 pattern.fullmatch(text) is not None, text)

    def test_invalid_bounds_or_blocks(self):
        for blocks, lo, hi in [([], 0, 1), ([""], 0, 1), (["a", "bb"], 0, 1),
                               (["ab"], 4, 2), (["ab"], -1, 1)]:
            with self.subTest(blocks=blocks, lo=lo, hi=hi), self.assertRaises(ValueError):
                demo.block_match("", blocks, lo, hi)

if __name__ == "__main__":
    unittest.main()

