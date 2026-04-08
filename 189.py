from typing import List


class Solution:
    def rotate(self, nums: List[int], k: int) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        k = k % len(nums)
        left_nums,right_nums = nums[-k:], nums[:-k]
        new_nums = left_nums+right_nums
        for i in range(len(nums)):
            nums[i] = new_nums[i]
