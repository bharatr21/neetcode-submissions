def hamming(word1, word2):
    n = len(word1)
    d = 0
    for i in range(n):
        if word1[i] != word2[i]:
            d += 1
    return (d == 1)

class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        if beginWord not in wordList:
            wordList.append(beginWord)
        n = len(wordList)
        adj = defaultdict(list)
        for i in range(n):
            for j in range(i):
                wi, wj = wordList[i], wordList[j]
                if hamming(wi, wj):
                    adj[wi].append(wj)
                    adj[wj].append(wi)
        vis = set()
        q = deque()
        q.append((beginWord, 1))
        while q:
            word, num = q.popleft()
            if word == endWord:
                return num
            if word in vis: continue
            vis.add(word)
            for nei in adj[word]:
                q.append((nei, num + 1))

        return 0
