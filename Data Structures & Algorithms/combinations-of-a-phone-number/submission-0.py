class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        d2k = {
            '2': ('a', 'b', 'c'),
            '3': ('d', 'e', 'f'),
            '4': ('g', 'h', 'i'),
            '5': ('j', 'k', 'l'),
            '6': ('m', 'n', 'o'),
            '7': ('p', 'q', 'r', 's'),
            '8': ('t', 'u', 'v'),
            '9': ('w', 'x', 'y', 'z')
        }
        n = len(digits)
        res, tmp = [], []
        def back(i):
            if i == n:
                if tmp:
                    res.append("".join(tmp))
                return
            for ch in d2k[digits[i]]:
                tmp.append(ch)
                back(i+1)
                tmp.pop()
        
        back(0)
        return res
