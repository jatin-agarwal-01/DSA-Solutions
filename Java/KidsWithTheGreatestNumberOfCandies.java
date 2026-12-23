import java.util.ArrayList;
import java.util.List;

class Solution {
    public List<Boolean> kidsWithCandies(int[] candies, int extraCandies) {
        int mostCandies = 0;
        for (int count : candies) {
            mostCandies = Math.max(mostCandies, count);
        }

        List<Boolean> result = new ArrayList<>(candies.length);
        for (int count : candies) {
            result.add(count + extraCandies >= mostCandies);
        }

        return result;
    }
}
