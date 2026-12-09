class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        result = 0

        for i, num in enumerate(nums):
            result += (i + 1) - num
        
        return result