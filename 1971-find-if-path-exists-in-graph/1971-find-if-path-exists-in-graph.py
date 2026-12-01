class Solution:
    def validPath(self, n: int, edges: list[list[int]], source: int, destination: int) -> bool:
        p = list(range(n))
        find = lambda x: x if p[x] == x else p.__setitem__(x, find(p[x])) or p[x]
        for u, v in edges: p[find(u)] = find(v)
        return find(source) == find(destination)