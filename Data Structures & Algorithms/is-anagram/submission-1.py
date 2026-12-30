class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t): 
            return False
        s_counts = {}
        for char in s:
            if char in s_counts:
                s_counts[char] += 1
            else:
                s_counts[char] = 1
        
        for char in t:
            if char not in s_counts:
                return False
            elif s_counts[char] <= 0:
                return False
            else:
                s_counts[char] -= 1
        
        return True