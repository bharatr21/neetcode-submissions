class Solution:
    def foreignDictionary(self, words: List[str]) -> str:
        n = len(words)
        adj = defaultdict(set)
        indeg = defaultdict(int)

        uniq = set([ch for word in words for ch in word])
        m = len(uniq)
        q = deque()
        vis = set()
        res = ""

        print(f"Uniq: {uniq}")

        def edge(word1, word2):
            if word1 == word2:
                return True
            l1, l2 = len(word1), len(word2)
            if l1 > l2 and word1[:l2] == word2[:l2]:
                return False
            if l1 < l2 and word1[:l1] == word2[:l1]:
                return True
            for i in range(min(l1, l2)):
                if word1[i] != word2[i]:
                    c1, c2 = word1[i], word2[i]
                    if c1 in adj[c2]:
                        return False
                    if c2 not in adj[c1]:
                        adj[c1].add(c2)
                        indeg[c2] += 1
                    return True
    
        for i in range(1, n):
            if not edge(words[i-1], words[i]):
                return ""

        for ch in uniq:
            if indeg[ch] == 0:
                q.append(ch)
        
        while q:
            ch = q.popleft()
            if ch in vis: continue
            vis.add(ch)
            res += ch
            for nei in adj[ch]:
                indeg[nei] -= 1
                if indeg[nei] == 0:
                    q.append(nei)

        return res if len(res) == m else ""