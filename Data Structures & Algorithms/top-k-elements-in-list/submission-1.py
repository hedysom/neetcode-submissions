class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        result = [[]for i in range(len(nums) + 1)]
        ret = []
        freq = {}
        
        for num in nums:
            freq[num] = 1 + freq.get(num, 0)
        
        for key, v in freq.items():
            result[v].append(key)
        
        for i in range(len(result) - 1, 0, -1):
            for val in result[i]:
                if len(ret) == k:
                    return ret
                ret.append(val)
                if len(ret) == k:
                    return ret