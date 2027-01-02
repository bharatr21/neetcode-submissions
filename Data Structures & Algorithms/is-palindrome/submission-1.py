class Solution:
    def isPalindrome(self, s: str) -> bool:
        cs = ''.join([ch.lower() for ch in s if ch.isalnum()])
        i, j = 0, len(cs) - 1
        while i < j:
            if cs[i] != cs[j]: return False
            i, j = i + 1, j - 1
        return True