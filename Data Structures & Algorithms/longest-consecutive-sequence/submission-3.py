class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums:
            return 0
        s = set(nums)
        m = min(s)
        M = max(s)
        ret = 1
        i = m
        longest = 1
        while(i<=M):
            if i in s and i + 1 in s:
                longest += 1
                if ret < longest:
                    ret = longest
            else:
                longest = 1
            i+=1
        return ret



            
