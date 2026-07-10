class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        result = []
        freq = {}
        
        for num in nums:
            freq[num] = 1 + freq.get(num, 0)

        max_heap = [(-val, key) for key, val in freq.items()]
        heapq.heapify(max_heap)

        for i in range(0,k,1):
            neg_val, key = heapq.heappop(max_heap)
            result.append(key)
        
        return result