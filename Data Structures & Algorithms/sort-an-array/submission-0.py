from _heapq import heapify
class Solution:
    def sortArray(self, nums: List[int]) -> List[int]:
        heapify(nums)
        res = []
        while nums:
            res.append(heapq.heappop(nums))
        return res