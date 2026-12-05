class Solution:
    def threeConsecutiveOdds(self, arr: list[int]) -> bool:
        return any(arr[i] % 2 == arr[i+1] % 2 == arr[i+2] % 2 == 1 for i in range(len(arr) - 2))