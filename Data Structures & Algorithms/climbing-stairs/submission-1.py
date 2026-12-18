class Solution:
   def climbStairs(self, n: int) -> int:
        def dfs(i):
            if i in cache:
                return cache[i]
            if i==n-1:
                return 1
            elif i==n-2:
                return 2
            elif i>=n:
                return 0
            
            res1 = dfs(i+1)
            res2 = dfs(i+2)
            cache[i] = res1+res2
            return cache[i]
        cache = {}
        return dfs(0)
			
			
