class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        tab = defaultdict(int)
        n = len(s)
        st = 0
        res = 0
        maxf= 0
        for en in range(n):
            tab[s[en]] += 1
            maxf = max(maxf, tab[s[en]])
            while (en - st + 1) - maxf > k:
                tab[s[st]] -= 1
                st += 1
            res = max(res, en - st + 1)
        return res