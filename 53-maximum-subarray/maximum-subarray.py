class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        max_s = nums[0]
        curr_sum = 0

        for num in nums:
            if curr_sum < 0:
                curr_sum = 0
            curr_sum += num
            if curr_sum > max_s:
                max_s = curr_sum

        return max_s