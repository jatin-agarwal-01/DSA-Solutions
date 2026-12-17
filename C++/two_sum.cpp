#include <unordered_map>
#include <vector>

class Solution {
public:
    std::vector<int> twoSum(std::vector<int>& nums, int target) {
        std::unordered_map<int, int> seen;

        for (int i = 0; i < static_cast<int>(nums.size()); ++i) {
            const auto match = seen.find(target - nums[i]);
            if (match != seen.end()) {
                return {match->second, i};
            }
            // Insert after checking so we never reuse the current index.
            seen[nums[i]] = i;
        }

        return {};
    }
};
