class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        indeces = {}
        for i in range(len(nums)):
            indeces[nums[i]] = i
        result = []
        for i in range(len(nums)):
            num = target - nums[i]
            j = indeces.get(num, -1)
            if (i != j & j != -1):
                result.append(i)
                result.append(j)
                break;
        return result
