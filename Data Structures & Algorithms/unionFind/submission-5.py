class UnionFind:
    
    def __init__(self, n: int):
        self.n = n
        self.comp = [i for i in range(n)]
        self.size = [1 for i in range(n)]
        self.count = n
        

    def find(self, x: int) -> int:
        if self.comp[x] == x:
            return x
        self.comp[x] = self.find(self.comp[x])
        return self.comp[x]

    def isSameComponent(self, x: int, y: int) -> bool:
        return self.find(x) == self.find(y)

    def union(self, x: int, y: int) -> bool:
        cx = self.find(x)
        cy = self.find(y)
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

    def getNumComponents(self) -> int:
        return self.count