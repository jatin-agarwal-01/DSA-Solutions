#include <vector>

class Solution {
public:
    std::vector<int> runningSum(std::vector<int>& nums) {
        std::vector<int> sums;
        sums.reserve(nums.size());
        int total = 0;

        for (int num : nums) {
            total += num;
            sums.push_back(total);
        }

        return sums;
    }
};
