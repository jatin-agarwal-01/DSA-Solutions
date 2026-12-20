# DSA Solutions

LeetCode solutions in C++, Java, and Python.

## 1. Two Sum

[Problem statement on LeetCode](https://leetcode.com/problems/two-sum/)

Given an array and a target, return the zero-based indices of two distinct elements whose values add up to the target.

| Language | Solution |
| --- | --- |
| C++ | [two_sum.cpp](C%2B%2B/two_sum.cpp) |
| Java | [TwoSum.java](Java/TwoSum.java) |
| Python | [two_sum.py](Python/two_sum.py) |

Each solution scans the array once and stores previously seen values and their indices in a hash map. For each value, it checks whether the map already contains `target - value`. Checking before inserting ensures the same index is never used twice.

- **Time:** O(n) on average
- **Space:** O(n)

**Example:** `nums = [2, 7, 11, 15]`, `target = 9` → `[0, 1]`.

## 1929. Concatenation of Array

[Problem statement on LeetCode](https://leetcode.com/problems/concatenation-of-array/)

Return a new array containing two copies of `nums` in the original order.

| Language | Solution |
| --- | --- |
| C++ | [concatenation_of_array.cpp](C%2B%2B/concatenation_of_array.cpp) |
| Java | [ConcatenationOfArray.java](Java/ConcatenationOfArray.java) |
| Python | [concatenation_of_array.py](Python/concatenation_of_array.py) |

The second copy starts at index `n`. Java writes each value at both `i` and `i + n`. C++ reserves space for both copies and appends the input twice. Python joins the lists with `nums + nums`.

- **Time:** O(n)
- **Space:** O(n) for the result, O(1) extra space

**Example:** `nums = [4, 7, 2]` → `[4, 7, 2, 4, 7, 2]`.

Each file contains a LeetCode-ready `Solution` class. Copy it into the editor for the corresponding language to run it there.
