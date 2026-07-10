class Solution:
    def merge(self, nums1: List[int], m: int, nums2: List[int], n: int) -> None:
        """
        Do not return anything, modify nums1 in-place instead.
        """
        def shift(start:int, finish:int) -> None:
            for j in range(start, finish + 1, -1):
                nums1[j] = nums1[j - 1]
        if n == 0:
            return
        if m == 0:
            for i in range(n):
                nums1[i] = nums2[i]
        for i in range(m, m+n, 1):
            nums1[i] = nums2[i - m]
        nums1.sort()
        '''
        k , l = 0, 0
        size = m
        while k < m and l < n:
            k = 0
            curr = nums2[l]
            while nums1[k] >= curr: 
                k += 1
            shift(size, k)
            nums1[k] = curr
            l += 1
        '''