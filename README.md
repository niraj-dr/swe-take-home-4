# Engineering Take-Home #4: Transformations & Search

Thanks for taking the time to work through this exercise. It's designed to take
roughly **2–3 hours**. We care much more about clear, correct, well-structured
code than about how many bonus tasks you finish.

## Background

`data/sequence.txt` contains a single line: a long stream of positive integers
separated by dots (`.`), e.g.

```
314.3132.946.1649.2801.2153.574.3008.122.2178. ...
```

Every value is in the range `1..3500`. There are several hundred thousand of
them, so please be mindful of memory and time complexity.

## Your task

Implement the functions stubbed out in `src/solution.py`.

1. **`parse_sequence(path)`** — read the file and return the integers in order.
2. **`prefix_sums(nums)`** — a list where element `i` is `sum(nums[0..i])`.
3. **`range_sum(nums, i, j)`** — the sum of `nums[i..j]` inclusive, in O(1) after
   an O(n) preprocessing step.
4. **`two_sum_exists(nums, target)`** — whether some `i < j` has
   `nums[i] + nums[j] == target`. O(n).
5. **`count_inversions(nums)`** — number of pairs `i < j` with
   `nums[i] > nums[j]`. Aim for O(n log n).

### Difficulty

Tasks 2–4 are warmups. Task 5 (inversion count) is the hard one — a naive O(n²)
scan will not finish on the real dataset; use a merge-sort or BIT approach.

## Constraints & expectations

- Standard library only (no `numpy`/`pandas`).
- Handle edge cases (empty input, out-of-range indices, no valid pair).
- Add tests. `tests/test_solution.py` has a couple to get you started.

## Running

```bash
python -m pytest
python -m src.solution
```

## What we evaluate

| Area | What we look for |
|------|------------------|
| Correctness | Right results on the dataset and edge cases |
| Complexity | Sensible time/space; no accidental quadratic blowups |
| Readability | Clear naming, small functions, useful comments |
| Testing | Meaningful tests, including edge cases |
| Communication | A short `NOTES.md` on approach & complexity |

## Submitting

Fork or clone this repo, commit your work, and share a link. Include a short
`NOTES.md` describing your approach, the complexity of each function, and what
you'd improve with more time.
