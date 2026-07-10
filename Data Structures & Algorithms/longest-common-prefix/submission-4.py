class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        result = ""
        for c in range(len(strs[0])):
            for s in strs:
                if c == len(s) or s[c] != strs[0][c]:
                    return result
            result = result + strs[0][c] 
        return result