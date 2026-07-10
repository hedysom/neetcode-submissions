class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        res = [i for i in range(2 * len(nums))]
        for n in range(len(nums)):
            res[n] = nums[n]
            res[len(nums) + n] = nums[n]
        return res 
        