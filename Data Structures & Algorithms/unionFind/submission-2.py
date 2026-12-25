class UnionFind:
    
    def __init__(self, n: int):
        self.n = n
        self.comp = [i for i in range(n)]
        self.rank = [1 for i in range(n)]
        self.count = n
        

    def find(self, x: int) -> int:
        if self.comp[x] == x:
            return x
        self.comp[x] = self.find(self.comp[x])
        return self.comp[x]

    def isSameComponent(self, x: int, y: int) -> bool:
        return self.find(self.comp[x]) == self.find(self.comp[y])

    def union(self, x: int, y: int) -> bool:
        cx = self.find(x)
        cy = self.find(y)
        if cx == cy:
            return False
        if self.rank[cx] >= self.rank[cy]:
            self.comp[cy] = cx
            if self.rank[cx] == self.rank[cy]:
                self.rank[cx] += 1
        else:
            self.comp[cx] = cy
        self.count -= 1
        return True

    def getNumComponents(self) -> int:
        return self.count