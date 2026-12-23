class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hsh = {}
        ret = []
        for i in range(len(nums)):
            diff = target - nums[i]
            if diff in hsh:
                ret.append(hsh[diff])
                ret.append(i)
            else:
                hsh[nums[i]] = i
        return ret