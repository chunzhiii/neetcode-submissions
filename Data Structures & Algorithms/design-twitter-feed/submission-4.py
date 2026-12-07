from collections import defaultdict
from itertools import count
import heapq
class Twitter:

    def __init__(self):
        self.tweets = defaultdict(list)
        self.following = defaultdict(set)
        self.counter = count()

    def get_time(self):
        return -next(self.counter)

    def postTweet(self, userId: int, tweetId: int) -> None:
        t = self.get_time()
        self.tweets[userId].append((t, tweetId))

    def getNewsFeed(self, userId: int) -> List[int]:
        feed = []
        for tweet in self.tweets[userId]:
            heapq.heappush(feed, tweet)
        following = self.following[userId]
        for follow in following:
            tweets = self.tweets[follow]
            for tweet in tweets:
                heapq.heappush(feed, tweet)
        
        res = []
        count = 0
        while feed and count < 10:
            tweet = heapq.heappop(feed)
            res.append(tweet[1])
            count += 1
        return res
        

    def follow(self, followerId: int, followeeId: int) -> None:
        self.following[followerId].add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        if followeeId in self.following[followerId]:
            self.following[followerId].remove(followeeId)
