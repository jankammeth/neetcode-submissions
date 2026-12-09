class Solution:
    def isPalindrome(self, s: str) -> bool:
        s1 = s.lower()
        
        s_new = ""

        for c in s1:
            if c.isalnum(): s_new = s_new + c

        print(s_new)
        return s_new == s_new[::-1]