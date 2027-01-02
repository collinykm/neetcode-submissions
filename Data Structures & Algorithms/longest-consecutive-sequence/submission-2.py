class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        ns = set(nums)
        
        max_length = 0

        for n in ns:
            if not (n-1) in ns:
                # meaning n is the start of a potential sequence
                length = 0
                
                for i in range(len(ns)):
                    if (n + i) in ns:
                        length += 1
                    else:
                        break
                
                if length > max_length:

                    max_length = length
        
        return max_length

