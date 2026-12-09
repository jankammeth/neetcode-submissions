class Solution:
    def isPalindrome(self, s: str) -> bool:
        
        s_new = ""

        for c in s:
            if c.isalnum(): s_new = s_new + c.lower()

        print(s_new)
        return s_new == s_new[::-1]