class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        tab = defaultdict(list)
        for s in strs:
            key = ''.join(sorted(s))
            tab[key].append(s)
        return list(tab.values())