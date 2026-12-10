class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        output = [1] * len(nums)

        product_left = 1
        for i in range(1, len(nums)):
            product_left *= nums[i - 1]
            output[i] *= product_left
        
        product_right = 1
        for i in range(len(nums) - 2, -1, -1):
            product_right *= nums[i + 1]
            output[i] *= product_right
        
        return output