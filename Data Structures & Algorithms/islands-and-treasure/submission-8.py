class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        
        visited = set()
        q = deque([])

        rows = len(grid)
        cols = len(grid[0])

        for i in range(rows):
            for j in range(cols):
                if grid[i][j]==0:
                    q.append((i,j))
                    visited.add((i, j))

        dist = 0

        def add(r, c):
            if r<0 or r==rows or c<0 or c==cols or (r, c) in visited \
                or grid[r][c]==-1:
                return
            visited.add((r, c))
            q.append((r, c))
        
        while q:
            for _ in range(len(q)):
                r, c = q.popleft()

                grid[r][c] = dist

                add(r+1, c)
                add(r-1, c)
                add(r, c-1)
                add(r, c+1)

            dist+=1