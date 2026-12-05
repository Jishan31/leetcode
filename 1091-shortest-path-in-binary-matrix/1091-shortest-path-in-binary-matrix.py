class Solution:
    def shortestPathBinaryMatrix(self, g: list[list[int]]) -> int:
        n = len(g)
        q = [(0, 0, 1)] if not g[0][0] and not g[n-1][n-1] else []
        if q: g[0][0] = 1
        
        for r, c, d in q:
            if r == n - 1 == c: return d
            for i in (-1, 0, 1):
                for j in (-1, 0, 1):
                    if 0 <= r+i < n and 0 <= c+j < n and not g[r+i][c+j]:
                        g[r+i][c+j] = 1
                        q.append((r+i, c+j, d+1))
        return -1