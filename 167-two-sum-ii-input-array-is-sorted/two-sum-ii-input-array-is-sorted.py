class Solution:
    def twoSum(self, numbers: list[int], target: int) -> list[int]:
        
         left = 0
         right = len(numbers)-1
         while left < right:

            s= numbers[left] + numbers[right]
            if s < target:
                left +=1
            elif s>target:
                right -= 1
            else:
                return [left+1,right+1]