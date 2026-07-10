class Solution:
    def validPalindrome(self, s: str) -> bool:

        def isPalindrome(t: str) -> bool:
            return t == t[::-1]
            
        if isPalindrome(s):
            return True

        i,j = 0, len(s) - 1
        while i <= j:
            if isPalindrome(s[:i] + s[i+1:]) or isPalindrome(s[:j-1] + s[j:]):
                return True
            i += 1
            j -= 1
        return False

        

