class TrieNode:
    def __init__(self):
        self.links = {}
        self.end = False

class Trie:
    def __init__(self):
        self.root = TrieNode()
    
    def add(self, word):
        node = self.root
        for ch in word:
            if ch not in node.links:
                node.links[ch] = TrieNode()
            node = node.links[ch]
        node.end = True
    
    def search(self, word):
        node = self.root
        for ch in word:
            if ch not in node.links:
                return False
            node = node.links[ch]
        return node.end
    
    def hasPrefix(self, prefix):
        node = self.root
        for ch in prefix:
            if ch not in node.links:
                return False
            node = node.links[ch]
        return True

class Solution:
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        m, n = len(board), len(board[0])
        res = set()
        trie = Trie()
        for word in words:
            trie.add(word)
        dirs = ((0, -1), (0, 1), (-1, 0), (1, 0))
        vis = set()
        def dfs(r, c, tmp):
            if trie.search(tmp):
                res.add(tmp)
            for i in range(4):
                nr, nc = r + dirs[i][0], c + dirs[i][1]
                if (0 <= nr < m and 0 <= nc < n) and (nr, nc) not in vis:
                    vis.add((nr, nc))
                    nex = tmp + board[nr][nc]
                    if trie.hasPrefix(nex):
                        dfs(nr, nc, nex)
                    vis.remove((nr, nc))

        for i in range(m):
            for j in range(n):
                if trie.hasPrefix(board[i][j]):
                    vis.add((i, j))
                    dfs(i, j, board[i][j])
                    vis.remove((i, j))

        return list(res)