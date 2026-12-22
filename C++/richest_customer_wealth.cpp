#include <algorithm>
#include <numeric>
#include <vector>

class Solution {
public:
    int maximumWealth(std::vector<std::vector<int>>& accounts) {
        int maxWealth = 0;

        for (const auto& customer : accounts) {
            int wealth = std::accumulate(customer.begin(), customer.end(), 0);
            maxWealth = std::max(maxWealth, wealth);
        }

        return maxWealth;
    }
};
