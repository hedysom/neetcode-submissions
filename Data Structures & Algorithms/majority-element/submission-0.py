class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        l = len(nums)
        dic = {}
        for n in nums:
            dic[n] = 1 + dic.get(n, 0)
            if(dic[n] >= int(l/2 + 1)):
                return n
        
