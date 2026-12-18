class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        
        class UnionFind:
            def __init__(self, n):
                self.rank = [0]*n
                self.parent = [i for i in range(n)]

            def find(self, i):
                if self.parent[i]==i:
                    return i

                self.parent[i] = self.find(self.parent[i])
                return self.parent[i]

            def merge(self, n1, n2):
                par1 = self.find(n1)
                par2 = self.find(n2)

                if par1!=par2:
                    if self.rank[par1]>self.rank[par2]:
                        self.parent[par2]=par1

                    elif self.rank[par2]>self.rank[par1]:
                        self.parent[par1]=par2

                    else:
                        self.parent[par1]=par2
                        self.rank[par2]+=1


                    return True
                    

                return False

        uf = UnionFind(n)
        for i, j in edges:
            uf.merge(i, j)

        count = 0
        for i, par in enumerate(uf.parent):
            if i==par:
                count+=1
            
        return count