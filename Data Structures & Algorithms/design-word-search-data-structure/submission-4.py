class TrieNode:
    def __init__(self):
        self.links = {}
        self.end = False

class WordDictionary:

    def __init__(self):
        self.root = TrieNode()

    def addWord(self, word: str) -> None:
        node = self.root
        for ch in word:
            if ch not in node.links:
                node.links[ch] = TrieNode()
            node = node.links[ch]
        node.end = True


    def search(self, word: str) -> bool:
        node = self.root
        n = len(word)
        def dfs(word, idx, node):
            if idx == n:
                return node.end
            cur = word[idx]
            if cur in node.links:
                nex = node.links[cur]
                return dfs(word, idx + 1, nex)
            elif cur == '.':
                for ch in node.links:
                    nex = node.links[ch]
                    if dfs(word, idx + 1, nex):
                        return True
            return False
                
        return dfs(word, 0, node)