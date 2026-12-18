class UnionFind:
    def __init__(self, n):
        self.par = {}
        self.rank = {}

        for i in range(n):
            self.par[i] = i
            self.rank[i] = 0
        
    def find(self, k):
        p = self.par[k]
        while p!=self.par[p]:
            self.par[p] = self.par[self.par[p]]
            p = self.par[p]
        
        return p

    def union(self, k1, k2):
        p1, p2 = self.par[k1], self.par[k2]
        if p1==p2:
            return False

        if self.rank[p1]>self.rank[p2]:
            self.par[p2]=p1
        elif self.rank[p1]<self.rank[p2]:
            self.par[p1]=p2
        else:
            self.par[p1]=p2
            self.rank[p2]+=1
        
        return True


class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        uf = UnionFind(n)

        for edge in edges:
            if not uf.union(edge[0], edge[1]):
                return False
        
        return len(set(uf.par.values()))==1
        