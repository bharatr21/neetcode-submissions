class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        tab = defaultdict(int)
        n = len(s)
        st = 0
        dup = 0
        res = 0
        for en in range(n):
            tab[s[en]] += 1
            if tab[s[en]] > 1: dup += 1
            while dup > 0 and st <= en:
                tab[s[st]] -= 1
                if tab[s[st]] == 1: dup -= 1
                st += 1
            res = max(res, en - st + 1)
            en += 1
        return res