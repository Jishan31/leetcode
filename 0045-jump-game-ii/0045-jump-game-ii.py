class Solution:
    def jump(self, nums: list[int]) -> int:
        j = e = f = 0
        for i, x in enumerate(nums[:-1]):
            f = max(f, i + x)
            if i == e: j, e = j + 1, f
        return j