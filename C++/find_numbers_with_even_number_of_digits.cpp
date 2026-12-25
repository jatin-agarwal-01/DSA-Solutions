#include <string>
#include <vector>

class Solution {
public:
    int findNumbers(std::vector<int>& nums) {
        int count = 0;

        for (int num : nums) {
            if (std::to_string(num).size() % 2 == 0) {
                ++count;
            }
        }

        return count;
    }
};
