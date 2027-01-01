from dataclasses import dataclass, field

@dataclass
class TrieNode:
    links: Dict[str, int] = field(default_factory=dict)
    end: bool = False

class PrefixTree:

    def __init__(self):
        self.root = TrieNode()

    def insert(self, word: str) -> None:
        node = self.root
        for ch in word:
            if ch not in node.links:
                node.links[ch] = TrieNode()
            node = node.links[ch]
        node.end = True

    def search(self, word: str) -> bool:
        node = self.root
        for ch in word:
            if ch not in node.links:
                return False
            node = node.links[ch]
        return node.end

    def startsWith(self, prefix: str) -> bool:
        node = self.root
        for ch in prefix:
            if ch not in node.links:
                return False
            node = node.links[ch]
        return True
        