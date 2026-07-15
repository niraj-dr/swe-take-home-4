"""Starter tests. Add your own — especially edge cases.

These use small, hand-checkable inputs and will fail until the corresponding
functions in src/solution.py are implemented.
"""

from src import solution

SAMPLE = [3, 1, 2, 2, 5, 4, 4, 4, 1]


def test_parse_sequence(tmp_path):
    p = tmp_path / "seq.txt"
    p.write_text("314.3132.946.1649.2801", encoding="ascii")
    assert solution.parse_sequence(str(p)) == [314, 3132, 946, 1649, 2801]


def test_prefix_sums():
    assert solution.prefix_sums(SAMPLE) == [3, 4, 6, 8, 13, 17, 21, 25, 26]


def test_range_sum():
    # nums[2..4] = 2 + 2 + 5 = 9
    assert solution.range_sum(SAMPLE, 2, 4) == 9
    # full range = 26
    assert solution.range_sum(SAMPLE, 0, len(SAMPLE) - 1) == 26


def test_two_sum_exists():
    # 3 + 4 == 7 exists
    assert solution.two_sum_exists(SAMPLE, 7) is True
    # nothing sums to 100
    assert solution.two_sum_exists(SAMPLE, 100) is False


def test_count_inversions():
    # hand-counted pairs i<j with nums[i] > nums[j] in SAMPLE => 13
    assert solution.count_inversions(SAMPLE) == 13
    # already ascending -> 0
    assert solution.count_inversions([1, 2, 3, 4]) == 0
