class Solution:
    def validPalindrome(self, s: str) -> bool:

        def isPalindrome(t: str) -> bool:
            i,j = 0, len(t) - 1
            while i <= j:
                if t[i] != t[j]:
                    return False
                i += 1
                j -= 1
            return True
        if isPalindrome(s):
            return True

        i,j = 0, len(s) - 1
        while i <= j:
            if isPalindrome(s[:i] + s[i+1:]) or isPalindrome(s[:j-1] + s[j:]):
                return True
            i += 1
            j -= 1
        return False

        

