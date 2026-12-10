class Solution:
    def climbStairs(self, n):
        if n <= 2:
            return n
        
        a = 1  # n=1 ki
        b = 2  # n=2 ki
        
        for i in range(3, n + 1):
            c = a + b
            a = b
            b = c
        
        return b