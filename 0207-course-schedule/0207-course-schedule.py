class Solution:
    def canFinish(self, numCourses: int, prerequisites: list[list[int]]) -> bool:
        adj = [[] for _ in range(numCourses)]
        for a, b in prerequisites:
            adj[b].append(a)
        state = [0] * numCourses  

        def has_cycle(u):
            if state[u] == 1: return True
            if state[u] == 2: return False
            state[u] = 1
            if any(has_cycle(v) for v in adj[u]): return True
            state[u] = 2
            return False

        return not any(has_cycle(i) for i in range(numCourses))