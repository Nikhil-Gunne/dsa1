class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        n  = len(nums)
        res = 0
        for i in range(n):
            maxEl = nums[i]
            minEl = nums[i]
            for j in range(i,n):
                maxEl = max(maxEl,nums[j])
                minEl = min(minEl,nums[j])
                res += maxEl - minEl
        return res
        