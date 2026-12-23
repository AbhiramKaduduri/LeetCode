class Solution:
    def sortedSquares(self, nums: list[int]) -> list[int]:
        n = len(nums)
        result = [0] * n

        left = 0
        right = n - 1
        write = n - 1

        while left <= right:
            left_val = abs(nums[left])
            right_val = abs(nums[right])

            if left_val > right_val:
                result[write] = left_val * left_val
                left += 1
            else:
                result[write] = right_val * right_val
                right -= 1

            write -= 1

        return result