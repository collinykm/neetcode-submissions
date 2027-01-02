class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        nums = {}
        for i in range(len(numbers)):
            nums[numbers[i]] = i

        # in case target is a sum of two equal numbers:
        if target%2==0 and target//2 in nums and numbers[nums[target//2] - 1] == target//2:
            return [nums[target//2], nums[target//2]+1]


        for n in numbers:
            if (target - n) in nums:
                return [nums[n] + 1, nums[target-n] + 1]