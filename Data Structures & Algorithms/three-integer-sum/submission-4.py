class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        results = []

        for a in range(len(nums)):
            if a > 0 and nums[a] == nums[a - 1]:
                continue

            left, right = a + 1, len(nums) - 1
            while left < right:
                total = nums[a] + nums[left] + nums[right]

                if total == 0:
                    results.append([nums[a], nums[left], nums[right]])
                
                if total > 0:
                    right -= 1
                    while right >= 0 and nums[right] == nums[right + 1]: right -= 1
                else:
                    left += 1
                    while left < len(nums) and nums[left] == nums[left - 1]: left += 1
        
        return results