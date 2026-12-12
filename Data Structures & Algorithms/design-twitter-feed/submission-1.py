class Twitter:

    def __init__(self):
        self.followings = defaultdict(set)
        self.tweets = defaultdict(list)
        self.count = 0

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.tweets[userId].append([self.count, tweetId])
        self.count -= 1


    def getNewsFeed(self, userId: int) -> List[int]:
        res = []
        minheap = []
        # iterate thru user's followings
        self.followings[userId].add(userId)
        for following in self.followings[userId]:
            if following in self.tweets and self.tweets[following]:
                index = len(self.tweets[following]) - 1
                count, tweetid = self.tweets[following][index]
                heapq.heappush(minheap, [count, tweetid, following, index])
        while len(res) < 10 and minheap:
            count, tweetid, following, index = heapq.heappop(minheap)
            res.append(tweetid)
            if index > 0:
                count, tweetid = self.tweets[following][index-1]
                heapq.heappush(minheap, [count, tweetid, following, index-1])
        return res


    def follow(self, followerId: int, followeeId: int) -> None:
        self.followings[followerId].add(followeeId)
        

    def unfollow(self, followerId: int, followeeId: int) -> None:
        self.followings[followerId].discard(followeeId)
        
