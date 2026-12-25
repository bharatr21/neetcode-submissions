class DSU:
    def __init__(self, n):
        self.n = n
        self.comp = [i for i in range(n+1)]
        self.size = [1 for i in range(n+1)]
        self.count = n
    
    def find(self, x):
        if self.comp[x] == x:
            return x
        self.comp[x] = self.find(self.comp[x])
        return self.comp[x]
    
    def sameComponent(self, x, y):
        return self.find(x) == self.find(y)

    def union(self, x, y):
        cx, cy = self.find(x), self.find(y)
        if cx == cy:
            return False
        if self.size[cx] < self.size[cy]:
            self.comp[cx] = cy
            self.size[cy] += self.size[cx]
        else:
            self.comp[cy] = cx
            self.size[cx] += self.size[cy]
        self.count -= 1
        return True

class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        n = len(edges)
        dsu = DSU(n)
        red = []
        for a, b in edges:
            flag = dsu.union(a, b)
            if not flag:
                red.append([a, b])

        for e in edges[::-1]:
            if e in red:
                return e
        return [-1, -1]

