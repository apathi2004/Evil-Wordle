"""
test_evil_wordle.py — Unit tests for Evil Wordle.

Run all tests:
    python test_evil_wordle.py

Run a specific class:
    python -m unittest test_evil_wordle.TestFastSort
"""

import unittest

from evil_wordle import (
    CORRECT_COLOR,
    WRONG_SPOT_COLOR,
    NOT_IN_WORD_COLOR,
    NO_COLOR,
    NUM_LETTERS,
    Keyboard,
    WordFamily,
    fast_sort,
    quick_sort,
    get_feedback_colors,
    get_feedback,
    color_word,
    get_attempt_label,
)


# ---------------------------------------------------------------------------
# fast_sort (Merge Sort)
# ---------------------------------------------------------------------------

class TestFastSort(unittest.TestCase):
    """Tests for the Merge Sort implementation."""

    def test_empty_list(self):
        self.assertEqual(fast_sort([]), [])

    def test_single_element(self):
        self.assertEqual(fast_sort([42]), [42])

    def test_integers(self):
        self.assertEqual(fast_sort([3, 1, 4, 1, 5, 9, 2, 6]), [1, 1, 2, 3, 4, 5, 6, 9])

    def test_already_sorted(self):
        self.assertEqual(fast_sort([1, 2, 3, 4, 5]), [1, 2, 3, 4, 5])

    def test_reverse_sorted(self):
        self.assertEqual(fast_sort([5, 4, 3, 2, 1]), [1, 2, 3, 4, 5])

    def test_floats(self):
        result = fast_sort([3.14, 1.0, 2.71])
        self.assertAlmostEqual(result[0], 1.0)
        self.assertAlmostEqual(result[1], 2.71)
        self.assertAlmostEqual(result[2], 3.14)

    def test_strings(self):
        self.assertEqual(
            fast_sort(["banana", "apple", "cherry"]),
            ["apple", "banana", "cherry"],
        )

    def test_does_not_mutate_original(self):
        original = [3, 1, 2]
        fast_sort(original)
        self.assertEqual(original, [3, 1, 2])

    def test_duplicates(self):
        self.assertEqual(fast_sort([2, 2, 1, 1, 3]), [1, 1, 2, 2, 3])


# ---------------------------------------------------------------------------
# quick_sort (Quick Sort)
# ---------------------------------------------------------------------------

class TestQuickSort(unittest.TestCase):
    """Tests for the Quick Sort implementation."""

    def test_empty_list(self):
        self.assertEqual(quick_sort([]), [])

    def test_single_element(self):
        self.assertEqual(quick_sort([7]), [7])

    def test_integers(self):
        self.assertEqual(quick_sort([5, 3, 8, 1, 9, 2]), [1, 2, 3, 5, 8, 9])

    def test_already_sorted(self):
        self.assertEqual(quick_sort([1, 2, 3, 4, 5]), [1, 2, 3, 4, 5])

    def test_reverse_sorted(self):
        self.assertEqual(quick_sort([5, 4, 3, 2, 1]), [1, 2, 3, 4, 5])

    def test_strings(self):
        self.assertEqual(
            quick_sort(["zebra", "ant", "mango"]),
            ["ant", "mango", "zebra"],
        )

    def test_duplicates(self):
        self.assertEqual(quick_sort([4, 4, 2, 2, 1]), [1, 2, 2, 4, 4])

    def test_does_not_mutate_original(self):
        original = [9, 1, 5]
        quick_sort(original)
        self.assertEqual(original, [9, 1, 5])

    def test_agrees_with_fast_sort(self):
        """Quick sort and merge sort must produce identical results."""
        data = [7, 2, 9, 1, 4, 6, 3, 8, 5]
        self.assertEqual(quick_sort(data), fast_sort(data))


# ---------------------------------------------------------------------------
# get_feedback_colors
# ---------------------------------------------------------------------------

class TestGetFeedbackColors(unittest.TestCase):
    """Tests for per-letter color feedback generation."""

    def test_all_correct(self):
        result = get_feedback_colors("apple", "apple")
        self.assertEqual(result, [CORRECT_COLOR] * 5)

    def test_all_not_in_word(self):
        result = get_feedback_colors("zzzzz", "aaaaa")
        self.assertEqual(result, [NOT_IN_WORD_COLOR] * 5)

    def test_correct_spot(self):
        # 'a' is correct in position 0 for both words
        result = get_feedback_colors("abcde", "axyzw")
        self.assertEqual(result[0], CORRECT_COLOR)

    def test_wrong_spot(self):
        # 'b' is in "crane" but not at position 0
        result = get_feedback_colors("crane", "beard")
        # 'e' at index 1 of "beard" — 'e' IS in "crane" but at position 4
        self.assertEqual(result[1], WRONG_SPOT_COLOR)

    def test_mixed_feedback(self):
        # secret="crane", guess="dance"
        result = get_feedback_colors("crane", "dance")
        self.assertEqual(result[4], CORRECT_COLOR)       # 'e' correct
        self.assertEqual(result[0], NOT_IN_WORD_COLOR)   # 'd' not in "crane"

    def test_duplicate_letters_not_double_counted(self):
        # secret="abbey", guess="allay"
        # 'a' at index 0 → CORRECT; second 'a' at index 3 → NOT_IN_WORD (already used)
        result = get_feedback_colors("abbey", "allay")
        self.assertEqual(result[0], CORRECT_COLOR)
        self.assertEqual(result[3], NOT_IN_WORD_COLOR)

    def test_result_length(self):
        result = get_feedback_colors("hello", "world")
        self.assertEqual(len(result), NUM_LETTERS)

    def test_no_none_values(self):
        result = get_feedback_colors("stare", "crane")
        self.assertNotIn(None, result)


# ---------------------------------------------------------------------------
# Keyboard
# ---------------------------------------------------------------------------

class TestKeyboard(unittest.TestCase):
    """Tests for the Keyboard class."""

    def test_initial_all_no_color(self):
        kb = Keyboard()
        for letter in "abcdefghijklmnopqrstuvwxyz":
            self.assertEqual(kb.colors[letter], NO_COLOR)

    def test_correct_color_applied(self):
        kb = Keyboard()
        kb.update([CORRECT_COLOR] + [NOT_IN_WORD_COLOR] * 4, "apple")
        self.assertEqual(kb.colors["a"], CORRECT_COLOR)

    def test_wrong_spot_applied(self):
        kb = Keyboard()
        kb.update([WRONG_SPOT_COLOR] + [NOT_IN_WORD_COLOR] * 4, "brave")
        self.assertEqual(kb.colors["b"], WRONG_SPOT_COLOR)

    def test_correct_not_overwritten_by_wrong_spot(self):
        kb = Keyboard()
        kb.update([CORRECT_COLOR] + [NOT_IN_WORD_COLOR] * 4, "abcde")
        kb.update([WRONG_SPOT_COLOR] + [NOT_IN_WORD_COLOR] * 4, "afghj")
        self.assertEqual(kb.colors["a"], CORRECT_COLOR)

    def test_not_in_word_not_overwritten_by_itself(self):
        kb = Keyboard()
        kb.update([NOT_IN_WORD_COLOR] * 5, "qrstu")
        kb.update([NOT_IN_WORD_COLOR] * 5, "qvwxy")
        self.assertEqual(kb.colors["q"], NOT_IN_WORD_COLOR)

    def test_str_is_string(self):
        kb = Keyboard()
        self.assertIsInstance(str(kb), str)

    def test_str_contains_all_letters(self):
        kb = Keyboard()
        kb_str = str(kb)
        # Strip ANSI codes to get raw letters
        import re
        plain = re.sub(r'\033\[[0-9;]*m', '', kb_str)
        for letter in "qwertyuiopasdfghjklzxcvbnm":
            self.assertIn(letter, plain)


# ---------------------------------------------------------------------------
# WordFamily
# ---------------------------------------------------------------------------

class TestWordFamily(unittest.TestCase):
    """Tests for the WordFamily class."""

    def test_difficulty_all_correct(self):
        wf = WordFamily((CORRECT_COLOR,) * 5, ["hello"])
        self.assertEqual(wf.difficulty, 0)

    def test_difficulty_all_wrong_spot(self):
        wf = WordFamily((WRONG_SPOT_COLOR,) * 5, ["hello"])
        self.assertEqual(wf.difficulty, 5)

    def test_difficulty_all_not_in_word(self):
        wf = WordFamily((NOT_IN_WORD_COLOR,) * 5, ["hello"])
        self.assertEqual(wf.difficulty, 10)

    def test_difficulty_mixed(self):
        colors = (CORRECT_COLOR, WRONG_SPOT_COLOR, NOT_IN_WORD_COLOR,
                  WRONG_SPOT_COLOR, NOT_IN_WORD_COLOR)
        wf = WordFamily(colors, ["hello"])
        # 0 + 1 + 2 + 1 + 2 = 6
        self.assertEqual(wf.difficulty, 6)

    def test_lt_larger_family_wins(self):
        wf_big = WordFamily((NOT_IN_WORD_COLOR,) * 5, ["a", "b", "c"])
        wf_small = WordFamily((NOT_IN_WORD_COLOR,) * 5, ["a"])
        self.assertTrue(wf_big < wf_small)

    def test_lt_same_size_higher_difficulty_wins(self):
        wf_hard = WordFamily((NOT_IN_WORD_COLOR,) * 5, ["a"])   # difficulty 10
        wf_easy = WordFamily((CORRECT_COLOR,) * 5, ["b"])        # difficulty 0
        self.assertTrue(wf_hard < wf_easy)

    def test_lt_raises_for_non_wordfamily(self):
        wf = WordFamily((CORRECT_COLOR,) * 5, ["hello"])
        with self.assertRaises(NotImplementedError):
            _ = wf < 42

    def test_not_lt_when_smaller(self):
        wf_small = WordFamily((NOT_IN_WORD_COLOR,) * 5, ["a"])
        wf_big = WordFamily((NOT_IN_WORD_COLOR,) * 5, ["a", "b", "c"])
        self.assertFalse(wf_small < wf_big)


# ---------------------------------------------------------------------------
# get_feedback (evil word-family selection)
# ---------------------------------------------------------------------------

class TestGetFeedback(unittest.TestCase):
    """Tests for the evil get_feedback word-family selection."""

    def test_returns_two_values(self):
        colors, words = get_feedback(["crane", "slate", "audio"], "raise")
        self.assertIsInstance(colors, list)
        self.assertIsInstance(words, list)

    def test_remaining_words_subset_of_original(self):
        original = ["crane", "slate", "audio", "bland", "trove"]
        _, remaining = get_feedback(original, "raise")
        for w in remaining:
            self.assertIn(w, original)

    def test_single_word_pool_correct_guess(self):
        colors, remaining = get_feedback(["hello"], "hello")
        self.assertEqual(remaining, ["hello"])
        self.assertEqual(colors, [CORRECT_COLOR] * 5)

    def test_feedback_colors_length(self):
        colors, _ = get_feedback(["crane", "slate"], "raise")
        self.assertEqual(len(colors), NUM_LETTERS)

    def test_chooses_largest_family(self):
        # All words give gray for 'zzzzz' guess → one big family
        words = ["crane", "slate", "audio"]
        colors, remaining = get_feedback(words, "zzzzz")
        # All should survive since 'z' appears in none of them
        self.assertEqual(len(remaining), 3)


# ---------------------------------------------------------------------------
# color_word
# ---------------------------------------------------------------------------

class TestColorWord(unittest.TestCase):
    """Tests for the color_word helper."""

    def test_single_color_string(self):
        result = color_word(CORRECT_COLOR, "a")
        self.assertIn("a", result)
        self.assertIn(CORRECT_COLOR, result)

    def test_list_of_colors(self):
        colors = [CORRECT_COLOR, NOT_IN_WORD_COLOR, WRONG_SPOT_COLOR,
                  CORRECT_COLOR, NOT_IN_WORD_COLOR]
        result = color_word(colors, "hello")
        self.assertIn("h", result)

    def test_length_mismatch_raises(self):
        with self.assertRaises(AssertionError):
            color_word([CORRECT_COLOR], "ab")


# ---------------------------------------------------------------------------
# get_attempt_label
# ---------------------------------------------------------------------------

class TestGetAttemptLabel(unittest.TestCase):
    """Tests for ordinal label generation."""

    def test_first(self):
        self.assertEqual(get_attempt_label(1), "1st")

    def test_second(self):
        self.assertEqual(get_attempt_label(2), "2nd")

    def test_third(self):
        self.assertEqual(get_attempt_label(3), "3rd")

    def test_fourth(self):
        self.assertEqual(get_attempt_label(4), "4th")

    def test_eleventh(self):
        self.assertEqual(get_attempt_label(11), "11th")

    def test_twelfth(self):
        self.assertEqual(get_attempt_label(12), "12th")

    def test_twenty_first(self):
        self.assertEqual(get_attempt_label(21), "21st")


if __name__ == "__main__":
    unittest.main()
