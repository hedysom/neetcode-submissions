class Solution:
    def tribonacci(self, n: int) -> int:
        tri = [0, 1, 1]
        if n == 0:
            return tri[0]
        if n == 1:
            return tri[1]
        if n == 2:
            return tri[2]
        tr = 0
        for i in range(2,n):
            tr = tri[0] + tri[1] + tri[2]
            tri[0] = tri[1]
            tri[1] = tri[2]
            tri[2] = tr
        return tr