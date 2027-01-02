class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        # max_s = nums[0]
        # curr_sum = 0

        # for num in nums:
        #     if curr_sum < 0:
        #         curr_sum = 0
        #     curr_sum += num
        #     if curr_sum > max_s:
        #         max_s = curr_sum

        # return max_s

        cur_max= nums[0]
        total_max=nums[0]

        for i in range(1,len(nums)):
            cur_max=max(cur_max+nums[i],nums[i])
            total_max = max(total_max,cur_max)

        return total_max