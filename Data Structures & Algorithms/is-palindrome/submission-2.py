class Solution:
    def isPalindrome(self, s: str) -> bool:
        chars = "".join(char for char in s if char.isalnum()).lower()
        for i in range(len(chars)//2):
            if chars[i] != chars[len(chars) - i - 1]:
                return False
        return True