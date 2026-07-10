import re

class Solution:
    def isPalindrome(self, s: str) -> bool:
        c = s.lower()
        c = re.sub(r'[^a-zA-Z0-9]', '', c)
        return c == c[::-1]