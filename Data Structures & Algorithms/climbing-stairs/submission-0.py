class Solution:
    def climbStairs(self, n: int) -> int:
        cache = {}
        def dfs(x):
            if x in cache:
                return cache[x]
            if x>=n:
                return 1
            elif x==n-1:
                return 1

            cache[x] = dfs(x+1) + dfs(x+2)
            return cache[x]

        return dfs(0)