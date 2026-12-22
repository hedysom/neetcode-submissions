class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        heapq._heapify_max(stones)
        while len(stones) > 1:
            x = heapq.heappop_max(stones)
            y = heapq.heappop_max(stones)
            if x == y:
                continue
            if x < y:
                heapq.heappush_max(stones, y-x)
            else:
                heapq.heappush_max(stones, x-y)
        if stones:
            return stones[0]
        return 0