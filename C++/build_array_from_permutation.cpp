#include <vector>

class Solution {
public:
    std::vector<int> buildArray(std::vector<int>& nums) {
        std::vector<int> result;
        result.reserve(nums.size());

        for (int index : nums) {
            result.push_back(nums[index]);
        }

        return result;
    }
};
