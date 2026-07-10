class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:
        Kwin = set()
        L = 0
        for R in range(len(nums)):
            if R - L > k:
                Kwin.remove(nums[L])
                L += 1
            if nums[R] in Kwin:
                return True
            Kwin.add(nums[R])
        return False