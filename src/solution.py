"""Take-home #4: transformations & search.

Implement the functions below. See README.md for the full brief.

The input file (``data/sequence.txt``) is a single line of dot-separated
positive integers, each in the range 1..3500, e.g. "314.3132.946.1649".
"""

from __future__ import annotations

import os
from typing import List

DEFAULT_DATA_PATH = os.path.join(
    os.path.dirname(os.path.dirname(__file__)), "data", "sequence.txt"
)


def parse_sequence(path: str = DEFAULT_DATA_PATH) -> List[int]:
    """Read ``path`` and return the integers in order.

    TODO: implement.
    """
    raise NotImplementedError


def prefix_sums(nums: List[int]) -> List[int]:
    """Return a list where element i equals sum(nums[0..i]).

    TODO: implement.
    """
    raise NotImplementedError


def range_sum(nums: List[int], i: int, j: int) -> int:
    """Return the sum of nums[i..j] inclusive.

    TODO: implement in O(1) after an O(n) preprocessing step.
    """
    raise NotImplementedError


def two_sum_exists(nums: List[int], target: int) -> bool:
    """Return True if some i < j has nums[i] + nums[j] == target.

    TODO: implement in O(n).
    """
    raise NotImplementedError


def count_inversions(nums: List[int]) -> int:
    """Return the number of pairs i < j with nums[i] > nums[j].

    TODO: implement in O(n log n) (merge sort or Fenwick tree).
    """
    raise NotImplementedError


def main() -> None:
    nums = parse_sequence()
    print("count:", len(nums))
    print("total sum:", prefix_sums(nums)[-1] if nums else 0)


if __name__ == "__main__":
    main()
