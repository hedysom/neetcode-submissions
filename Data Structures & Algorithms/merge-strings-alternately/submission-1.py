class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        i = 0 
        res = []
        minLen = min(len(word1), len(word2))
        while i < minLen:
            res.append(word1[i]) 
            res.append(word2[i]) 
            i += 1
        if (len(word1) > len(word2)):
            while i < len(word1):
                res.append(word1[i]) 
                i += 1
        else:
            while i < len(word2):
                res.append(word2[i]) 
                i += 1
        return''.join(res)
