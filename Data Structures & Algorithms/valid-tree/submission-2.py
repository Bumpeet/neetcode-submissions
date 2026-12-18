class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        
        adj = defaultdict(list)

        for i, j in edges:
            adj[i].append(j)
            adj[j].append(i)

        visited = set()

        def dfs(node, par):
            if node in visited:
                return False

            visited.add(node)

            for dest in adj[node]:

                if dest==par:
                    continue
                else:
                    if not dfs(dest, node):
                        return False

            return True

        return dfs(0, -1) and len(visited)==n

