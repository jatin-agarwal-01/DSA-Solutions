#include <string>

class Solution {
public:
    std::string defangIPaddr(std::string address) {
        std::string result;
        result.reserve(address.size() + 8);

        for (char character : address) {
            if (character == '.') {
                result += "[.]";
            } else {
                result += character;
            }
        }

        return result;
    }
};
