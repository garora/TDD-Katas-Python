import unittest

from natural_sort import natural_sort, natural_sort_key


class NaturalSortTests(unittest.TestCase):
    def test_numeric_runs_are_compared_by_value(self):
        names = ["file10", "file2", "file1"]
        self.assertEqual(["file1", "file2", "file10"], natural_sort(names))
        self.assertEqual(["file10", "file2", "file1"], names)

    def test_mixed_numbers_and_suffixes(self):
        self.assertEqual(
            ["1", "1A", "2", "2S", "3"],
            sorted(["3", "2S", "2", "1A", "1"], key=natural_sort_key),
        )

    def test_each_numeric_run_matters(self):
        self.assertEqual(
            ["v2.3", "v2.10", "v12.1"],
            natural_sort(("v2.10", "v12.1", "v2.3")),
        )

    def test_leading_zeroes_do_not_break_ties_or_hide_later_runs(self):
        names = ["a02b10", "a2b3", "a02b03", "a2b03", "a0b1"]
        self.assertEqual(
            ["a0b1", "a2b3", "a02b03", "a2b03", "a02b10"],
            natural_sort(names),
        )

    def test_text_is_case_sensitive(self):
        self.assertEqual(["", "A10", "a2"], natural_sort(["a2", "", "A10"]))
        self.assertEqual([], natural_sort([]))

    def test_decimal_runs_can_use_other_scripts_and_be_long(self):
        large = "9" * 5000
        self.assertEqual(["٢", "10", large], natural_sort([large, "10", "٢"]))

    def test_rejects_non_sequences_and_bare_strings(self):
        for values in (None, 42, "file2", b"file2", {"file1", "file2"}):
            with self.subTest(values=values), self.assertRaises(TypeError):
                natural_sort(values)

    def test_rejects_non_string_elements(self):
        with self.assertRaises(TypeError):
            natural_sort(["valid", None])
        with self.assertRaises(TypeError):
            natural_sort_key(123)


if __name__ == "__main__":
    unittest.main()
