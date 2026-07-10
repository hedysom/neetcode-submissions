class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        res = nums
        for n in range(len(nums)):
            res.append(nums[n])
        return res 
        