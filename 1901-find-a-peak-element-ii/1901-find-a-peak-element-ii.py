class Solution:
    def findPeakGrid(self, mat: list[list[int]]) -> list[int]:
        l, r = 0, len(mat[0]) - 1
        while l < r:
            m = (l + r) // 2
            row = max(range(len(mat)), key=lambda i: mat[i][m])
            if mat[row][m] < mat[row][m + 1]:
                l = m + 1
            else:
                r = m
        return [max(range(len(mat)), key=lambda i: mat[i][l]), l]