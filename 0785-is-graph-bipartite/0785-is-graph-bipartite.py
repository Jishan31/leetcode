class Solution:
    def isBipartite(self, graph: list[list[int]]) -> bool:
        c = {}
        def dfs(u, col):
            c[u] = col
            return all(c[v] == 1 - col if v in c else dfs(v, 1 - col) for v in graph[u])
        return all(i in c or dfs(i, 0) for i in range(len(graph)))