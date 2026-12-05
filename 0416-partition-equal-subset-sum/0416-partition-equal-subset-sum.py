class Solution:
    def canPartition(self, nums: list[int]) -> bool:
        s = sum(nums)
        dp = 1
        for x in nums: dp |= dp << x
        return s % 2 == 0 and bool(dp & (1 << (s // 2)))