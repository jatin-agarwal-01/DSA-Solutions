#include <algorithm>
#include <vector>

class Solution {
public:
    int maxProfit(std::vector<int>& prices) {
        int lowestPrice = prices[0];
        int highestProfit = 0;

        for (int i = 1; i < static_cast<int>(prices.size()); ++i) {
            highestProfit = std::max(highestProfit, prices[i] - lowestPrice);
            lowestPrice = std::min(lowestPrice, prices[i]);
        }

        return highestProfit;
    }
};
