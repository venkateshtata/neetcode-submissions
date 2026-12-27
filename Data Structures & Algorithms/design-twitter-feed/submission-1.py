import heapq
from collections import defaultdict
from typing import List

class Twitter:

    def __init__(self):
        self.time = 0
        self.tweets = defaultdict(list)
        self.following = defaultdict(set)


    def postTweet(self, userId: int, tweetId: int) -> None:
        self.time += 1
        self.tweets[userId].append((self.time, tweetId))


    def getNewsFeed(self, userId: int) -> List[int]:
        heap = []
        for user in self.following[userId] | {userId}:
            if self.tweets[user]:
                i = len(self.tweets[user]) - 1
                time, tweetId = self.tweets[user][i]
                heap.append((-time, tweetId, user, i))
        heapq.heapify(heap)

        feed = []
        while heap and len(feed) < 10:
            time, tweetId, user, i = heapq.heappop(heap)
            feed.append(tweetId)
            if i > 0:
                time, tweetId = self.tweets[user][i - 1]
                heapq.heappush(heap, (-time, tweetId, user, i - 1))
        return feed


    def follow(self, followerId: int, followeeId: int) -> None:
        self.following[followerId].add(followeeId)


    def unfollow(self, followerId: int, followeeId: int) -> None:
        self.following[followerId].discard(followeeId)
        
