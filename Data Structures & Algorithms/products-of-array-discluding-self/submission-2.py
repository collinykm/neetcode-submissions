class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        
        right_prod = [1]

        for i in range(len(nums) - 1):
            right_prod.append(right_prod[-1] * nums[i])

        left_prod = [1]

        for i in range(len(nums)-1, 0, -1):
            left_prod.append(left_prod[-1] * nums[i])
        
        output = []
        for i in range(len(nums)):
            output.append(right_prod[i] * left_prod[len(nums)-1-i])

        return output