class Solution:
    def maxProbability(self, n: int, edges: list[list[int]], succProb: list[float], start: int, end: int) -> float:
        p = [0.0] * n
        p[start] = 1.0
        for _ in range(n - 1):
            updated = False
            for (u, v), w in zip(edges, succProb):
                if p[u] * w > p[v]: p[v], updated = p[u] * w, True
                if p[v] * w > p[u]: p[u], updated = p[v] * w, True
            if not updated: break
        return p[end]