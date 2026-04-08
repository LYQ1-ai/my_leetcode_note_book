from typing import List


class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        prefix_max_sum = nums[0]
        max_sum = prefix_max_sum
        if len(nums) == 1:
            return nums[0]
        for num in nums[1:]:
            prefix_max_sum = num + max(prefix_max_sum, 0)
            max_sum = max(prefix_max_sum, max_sum)

        return max_sum


sol = Solution()
print(sol.maxSubArray([-1,-2]))