#include <algorithm>
#include <vector>

class Solution {
public:
    int findMaxConsecutiveOnes(std::vector<int>& nums) {
        int streak = 0;
        int longest = 0;

        for (int num : nums) {
            if (num == 1) {
                ++streak;
                longest = std::max(longest, streak);
            } else {
                streak = 0;
            }
        }

        return longest;
    }
};
