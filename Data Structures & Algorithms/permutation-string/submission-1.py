class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        c1 = Counter(s1)
        m, n = len(s1), len(s2)
        for i in range(n - m + 1):
            c2 = Counter(s2[i:i+m])
            if c1 == c2:
                return True
        return False