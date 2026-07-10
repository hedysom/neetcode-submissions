class Solution:
    def isPalindrome(self, s: str) -> bool:
        L = 0
        R = len(s) - 1
        while L < R:
            while L < R and not self.isAlphaNum(s[L]):
                L += 1
            while R > L and not self.isAlphaNum(s[R]):
                R -= 1
            if s[L].lower() != s[R].lower():
                return False
            L += 1
            R -= 1
        return True
    
    def isAlphaNum(self, c) -> bool:
        val = ord(c)
        if (ord("A") <= val <= ord("Z") or
            ord("0") <= val <= ord("9") or
            ord("a") <= val <= ord("z")):
            return True
        else:
            return False
        