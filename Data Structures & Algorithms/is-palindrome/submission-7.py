class Solution:
    def isPalindrome(self, s: str) -> bool:
        s = s.lower()
        l = 0
        r = len(s) - 1
        while r >= l:

            if s[l].isalnum() is False:
                l += 1
                continue
            if s[r].isalnum() is False:
                r -= 1
                print("gurt")
                continue
            if s[l] != s[r]:
                return False
            l += 1
            r -= 1
        return True
            