class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        n = len(nums)
        res = set()
        for i in range(n):
            tgt = -nums[i]
            j, k = i + 1, n - 1
            while j < k:
                csum = nums[j] + nums[k]
                if csum == tgt:
                    res.add((nums[i], nums[j], nums[k]))
                    j += 1
                    k -= 1
                elif csum < tgt:
                    j += 1
                else:
                    k -= 1
        print(f"Res: {res}")
        return [[a, b, c] for a, b, c in res]
