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

## 1480. Running Sum of 1d Array

[Problem statement on LeetCode](https://leetcode.com/problems/running-sum-of-1d-array/)

Return an array where each entry gives the sum of all values up to and including that position.

| Language | Solution |
| --- | --- |
| C++ | [running_sum_of_1d_array.cpp](C%2B%2B/running_sum_of_1d_array.cpp) |
| Java | [RunningSumOf1dArray.java](Java/RunningSumOf1dArray.java) |
| Python | [running_sum_of_1d_array.py](Python/running_sum_of_1d_array.py) |

Start with `total = 0`. Add each number to `total` and store the new total in `sums`. Each step needs just one addition, and the input stays unchanged.

- **Time:** O(n)
- **Space:** O(n) for the result, O(1) extra space

**Example:** `nums = [4, -2, 0, 5]` → `[4, 2, 2, 7]`.

## 1672. Richest Customer Wealth

[Problem statement on LeetCode](https://leetcode.com/problems/richest-customer-wealth/)

Each row of `accounts` lists one customer's bank balances. Return the largest total held by any customer.

| Language | Solution |
| --- | --- |
| C++ | [richest_customer_wealth.cpp](C%2B%2B/richest_customer_wealth.cpp) |
| Java | [RichestCustomerWealth.java](Java/RichestCustomerWealth.java) |
| Python | [richest_customer_wealth.py](Python/richest_customer_wealth.py) |

Sum each row separately and keep the largest sum seen so far. In the example below, the first customer has the largest single balance, but the second customer has more money overall.

- **Time:** O(m × n) for m customers and n banks
- **Space:** O(1) extra space

**Example:** `accounts = [[9, 1], [6, 7]]` → `13`.

## 1431. Kids With the Greatest Number of Candies

[Problem statement on LeetCode](https://leetcode.com/problems/kids-with-the-greatest-number-of-candies/)

For each child, decide whether giving them all the extra candies would put them in first place, including a tie.

| Language | Solution |
| --- | --- |
| C++ | [kids_with_the_greatest_number_of_candies.cpp](C%2B%2B/kids_with_the_greatest_number_of_candies.cpp) |
| Java | [KidsWithTheGreatestNumberOfCandies.java](Java/KidsWithTheGreatestNumberOfCandies.java) |
| Python | [kids_with_the_greatest_number_of_candies.py](Python/kids_with_the_greatest_number_of_candies.py) |

Find the largest starting count once. Then compare each child's count plus `extraCandies` against that same maximum. The first child below reaches exactly 6, so the comparison uses `>=`.

- **Time:** O(n)
- **Space:** O(n) for the result, O(1) extra space

**Example:** `candies = [4, 6, 3]`, `extraCandies = 2` → `[true, true, false]`.

## 485. Max Consecutive Ones

[Problem statement on LeetCode](https://leetcode.com/problems/max-consecutive-ones/)

Find the length of the longest uninterrupted run of ones in a binary array.

| Language | Solution |
| --- | --- |
| C++ | [max_consecutive_ones.cpp](C%2B%2B/max_consecutive_ones.cpp) |
| Java | [MaxConsecutiveOnes.java](Java/MaxConsecutiveOnes.java) |
| Python | [max_consecutive_ones.py](Python/max_consecutive_ones.py) |

Each `1` extends the current streak. A `0` resets the streak but leaves the longest run unchanged. Updating `longest` as the streak grows also counts a run that ends at the last element.

- **Time:** O(n)
- **Space:** O(1) extra space

**Example:** `nums = [1, 0, 1, 1, 1, 1]` → `4`.

## 1295. Find Numbers with Even Number of Digits

[Problem statement on LeetCode](https://leetcode.com/problems/find-numbers-with-even-number-of-digits/)

Count how many positive integers in `nums` have an even number of decimal digits.

| Language | Solution |
| --- | --- |
| C++ | [find_numbers_with_even_number_of_digits.cpp](C%2B%2B/find_numbers_with_even_number_of_digits.cpp) |
| Java | [FindNumbersWithEvenNumberOfDigits.java](Java/FindNumbersWithEvenNumberOfDigits.java) |
| Python | [find_numbers_with_even_number_of_digits.py](Python/find_numbers_with_even_number_of_digits.py) |

Convert each number to a string and check whether its length is divisible by two. In the example below, both `15` and `1000` count because they have two and four digits respectively.

- **Time:** O(n × d) for n numbers with at most d digits each
- **Space:** O(d) for one temporary string

**Example:** `nums = [8, 15, 200, 1000]` → `2`.

## 1470. Shuffle the Array

[Problem statement on LeetCode](https://leetcode.com/problems/shuffle-the-array/)

Interleave the two equal halves of `nums`, starting with the first half. Keep the original order within each half.

| Language | Solution |
| --- | --- |
| C++ | [shuffle_the_array.cpp](C%2B%2B/shuffle_the_array.cpp) |
| Java | [ShuffleTheArray.java](Java/ShuffleTheArray.java) |
| Python | [shuffle_the_array.py](Python/shuffle_the_array.py) |

The second half starts at index `n`. For every index `i` in the first half, place `nums[i]` and `nums[n + i]` next to each other in the result.

- **Time:** O(n) for n pairs
- **Space:** O(n) for the result, O(1) extra space

**Example:** `nums = [4, 8, 3, 7]`, `n = 2` → `[4, 3, 8, 7]`.

## 1920. Build Array from Permutation

[Problem statement on LeetCode](https://leetcode.com/problems/build-array-from-permutation/)

Use each value in `nums` as an index into the same array. Collect the values at those indices in order.

| Language | Solution |
| --- | --- |
| C++ | [build_array_from_permutation.cpp](C%2B%2B/build_array_from_permutation.cpp) |
| Java | [BuildArrayFromPermutation.java](Java/BuildArrayFromPermutation.java) |
| Python | [build_array_from_permutation.py](Python/build_array_from_permutation.py) |

For each position `i`, store `nums[nums[i]]` in a separate result array so later lookups still use the original values. In the example below, `nums[0]` is `2`, so the first output is `nums[2]`, which is `1`.

- **Time:** O(n)
- **Space:** O(n) for the result, O(1) extra space

**Example:** `nums = [2, 0, 1]` → `[1, 2, 0]`.
## 1732. Find the Highest Altitude

[Problem statement on LeetCode](https://leetcode.com/problems/find-the-highest-altitude/)

Starting at altitude 0, apply each net altitude change in `gain` and return the highest altitude reached.

| Language | Solution |
| --- | --- |
| C++ | [find_the_highest_altitude.cpp](C%2B%2B/find_the_highest_altitude.cpp) |
| Java | [FindTheHighestAltitude.java](Java/FindTheHighestAltitude.java) |
| Python | [find_the_highest_altitude.py](Python/find_the_highest_altitude.py) |

Keep a running altitude and update the highest value after every change. Initializing the highest altitude to 0 also handles routes that never rise above the starting point.

- **Time:** O(n)
- **Space:** O(1) extra space

**Example:** `gain = [-5, 1, 5, 0, -7]` → `1`.


## 121. Best Time to Buy and Sell Stock

[Problem statement on LeetCode](https://leetcode.com/problems/best-time-to-buy-and-sell-stock/)

Given daily stock prices, choose one day to buy and a later day to sell. Return the largest possible profit, or 0 if no profitable transaction exists.

| Language | Solution |
| --- | --- |
| C++ | [best_time_to_buy_and_sell_stock.cpp](C%2B%2B/best_time_to_buy_and_sell_stock.cpp) |
| Java | [BestTimeToBuyAndSellStock.java](Java/BestTimeToBuyAndSellStock.java) |
| Python | [best_time_to_buy_and_sell_stock.py](Python/best_time_to_buy_and_sell_stock.py) |

Track the lowest price seen so far. At each later price, calculate the profit from buying at that minimum and update the best profit. Then update the minimum for future selling days.

- **Time:** O(n)
- **Space:** O(1) extra space

**Example:** `prices = [7, 1, 5, 3, 6, 4]` → `5`.

## 1108. Defanging an IP Address

[Problem statement on LeetCode](https://leetcode.com/problems/defanging-an-ip-address/)

Replace every period in a valid IPv4 address with the string "[.]".

| Language | Solution |
| --- | --- |
| C++ | [defanging_an_ip_address.cpp](C%2B%2B/defanging_an_ip_address.cpp) |
| Java | [DefangingAnIPAddress.java](Java/DefangingAnIPAddress.java) |
| Python | [defanging_an_ip_address.py](Python/defanging_an_ip_address.py) |

Scan the address once and append "[.]" whenever a period is found; copy every other character unchanged.

- **Time:** O(n), where n is the address length
- **Space:** O(n) for the returned string

**Example:** `address = "1.1.1.1"` → `"1[.]1[.]1[.]1"`.

Each file contains a LeetCode-ready `Solution` class. Copy it into the editor for the corresponding language to run it there.
