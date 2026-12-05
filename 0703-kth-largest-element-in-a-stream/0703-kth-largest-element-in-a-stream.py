import heapq

class KthLargest:
    def __init__(self, k: int, nums: list[int]):
        self.k, self.h = k, heapq.nlargest(k, nums)
        heapq.heapify(self.h)

    def add(self, val: int) -> int:
        (heapq.heappush if len(self.h) < self.k else heapq.heappushpop)(self.h, val)
        return self.h[0]