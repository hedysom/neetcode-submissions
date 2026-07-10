class Solution:
    def climbStairs(self, n: int) -> int:
        lst = [1, 1]
        while n > 1 :
            new = lst[0] + lst[1]
            lst[1] = lst[0]
            lst[0] = new
            n = n -1
        return lst[0]