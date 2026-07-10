import re

class Solution:
    def isPalindrome(self, s: str) -> bool:
        c = s.lower()
        c = ''.join(char for char in c if char.isalnum())
        return c == c[::-1]