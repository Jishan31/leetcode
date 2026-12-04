from collections import defaultdict
import heapq

class Twitter:
    def __init__(self):
        self.t = 0
        self.tw = defaultdict(list)
        self.fl = defaultdict(set)

    def postTweet(self, u: int, id: int) -> None:
        self.t -= 1
        self.tw[u].append((self.t, id))

    def getNewsFeed(self, u: int) -> list[int]:
        tweets = (self.tw[f][-10:] for f in self.fl[u] | {u})
        return [id for _, id in heapq.nsmallest(10, (x for sub in tweets for x in sub))]

    def follow(self, u: int, f: int) -> None:
        self.fl[u].add(f)

    def unfollow(self, u: int, f: int) -> None:
        self.fl[u].discard(f)