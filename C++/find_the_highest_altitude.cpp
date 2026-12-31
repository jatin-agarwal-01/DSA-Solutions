#include <algorithm>
#include <vector>

class Solution {
public:
    int largestAltitude(std::vector<int>& gain) {
        int altitude = 0;
        int highest = 0;

        for (int change : gain) {
            altitude += change;
            highest = std::max(highest, altitude);
        }

        return highest;
    }
};
