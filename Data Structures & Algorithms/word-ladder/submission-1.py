def valid(word1: str, word2: str) -> bool:
    n = len(word1)
    d = 0
    for i in range(n):
        if word1[i] != word2[i]:
            d += 1
    return (d == 1)

class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        if endWord not in wordList: return 0
        adj = defaultdict(list)
        if beginWord not in wordList:
            wordList.append(beginWord)
        n = len(wordList)
        for i in range(n):
            for j in range(i):
                wi, wj = wordList[i], wordList[j]
                if valid(wi, wj):
                    adj[wi].append(wj)
                    adj[wj].append(wi)
        q = deque()
        vis = set()
        q.append((beginWord, 1))
        vis.add(beginWord)
        while q:
            cur, dist = q.popleft()
            if cur == endWord:
                return dist
            for nei in adj[cur]:
                if nei not in vis:
                    vis.add(nei)
                    q.append((nei, dist + 1))

        return 0