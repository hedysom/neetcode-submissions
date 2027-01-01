class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prod = 1
        zeros = 0
        res = [0] * len(nums)
        for n in nums:
            if n == 0:
                zeros += 1
                continue
            prod *= n
        if zeros > 1:
            return [0] * len(nums)
        for i in range(len(nums)):
            if nums[i] == 0:
                res = [0] * len(nums)
                res[i] = prod
                return res
            res[i] = int(prod / nums[i])
        return res