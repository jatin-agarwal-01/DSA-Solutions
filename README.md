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

Each file contains a LeetCode-ready `Solution` class. Copy it into the editor for the corresponding language to run it there.
