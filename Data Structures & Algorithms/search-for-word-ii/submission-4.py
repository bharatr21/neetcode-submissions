class TrieNode:
    def __init__(self):
        self.links = {}
        self.word = None

class Trie:
    def __init__(self):
        self.root = TrieNode()
    
    def add(self, word):
        node = self.root
        for ch in word:
            if ch not in node.links:
                node.links[ch] = TrieNode()
            node = node.links[ch]
        node.word = word

class Solution:
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        m, n = len(board), len(board[0])
        res = set()
        trie = Trie()
        for word in words:
            trie.add(word)
        dirs = ((0, -1), (0, 1), (-1, 0), (1, 0))
        vis = set()
        root = trie.root

        def dfs(r, c, node):
            if node.word:
                res.add(node.word)
                node.word = None
            for i in range(4):
                nr, nc = r + dirs[i][0], c + dirs[i][1]
                if (0 <= nr < m and 0 <= nc < n) and (nr, nc) not in vis:
                    vis.add((nr, nc))
                    ch = board[nr][nc]
                    if ch in node.links:
                        dfs(nr, nc, node.links[ch])
                    vis.remove((nr, nc))

        for i in range(m):
            for j in range(n):
                ch = board[i][j]
                if ch in root.links:
                    node = root.links[ch]
                    vis.add((i, j))
                    dfs(i, j, node)
                    vis.remove((i, j))

        return list(res)