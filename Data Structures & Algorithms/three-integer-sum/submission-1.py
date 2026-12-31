class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        res = []
        for i in range(len(nums)):
            if nums[i] > 0:
                break
            j = i + 1
            l = len(nums) - 1
            if i > 0 and nums[i - 1] == nums[i]:
                continue
            while j < l:
                s = nums[i] + nums[j] + nums[l]
                if s > 0:
                    l -= 1
                elif s < 0:
                    j += 1
                else:
                    res.append([nums[i], nums[j], nums[l]])
                    l -= 1
                    j += 1
                    while nums[j - 1] == nums[j] and j <= l:
                        j += 1
        return res