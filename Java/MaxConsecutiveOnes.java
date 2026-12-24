class Solution {
    public int findMaxConsecutiveOnes(int[] nums) {
        int streak = 0;
        int longest = 0;

        for (int num : nums) {
            if (num == 1) {
                streak++;
                longest = Math.max(longest, streak);
            } else {
                streak = 0;
            }
        }

        return longest;
    }
}
