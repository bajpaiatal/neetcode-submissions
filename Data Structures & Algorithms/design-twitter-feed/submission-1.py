import heapq
class Twitter:

    def __init__(self):
        self.followee = {}
        self.tweets = {}
        self.count = 0


    def postTweet(self, userId: int, tweetId: int) -> None:
        self.tweets[userId] = self.tweets.get(userId, []) + [(self.count, tweetId)]
        self.count += 1


    def getNewsFeed(self, userId: int) -> List[int]:
        hp = []
        followees = self.followee.get(userId)
        # print(self.tweets)
        if not followees:
            followees = {userId,}
        else:
            followees.add(userId)
        for fol in followees:
            # fol, self.tweets[fol], index
            if fol in self.tweets and self.tweets[fol]:
                val = (-1*self.tweets[fol][-1][0], self.tweets[fol][-1][1], fol, len(self.tweets[fol])-1)
                heapq.heappush(hp, val)
        # print(hp)
        res = []
        while len(res)<10 and hp:
            temp = heapq.heappop(hp)
            res.append(temp[1])
            fol = temp[2]
            if temp[3]>0 and fol in self.tweets and self.tweets[fol]:
                val = (-1*self.tweets[fol][temp[3]-1][0], self.tweets[fol][temp[3]-1][1], fol, temp[3]-1)
                heapq.heappush(hp, val)
        return res


    def follow(self, followerId: int, followeeId: int) -> None:
        if followerId not in self.followee:
            self.followee[followerId] = set()
        self.followee[followerId].add(followeeId)


    def unfollow(self, followerId: int, followeeId: int) -> None:
        if followerId in self.followee and self.followee[followerId] and followeeId in self.followee[followerId]:
            self.followee[followerId].remove(followeeId)
            if not self.followee[followerId]:
                del self.followee[followerId]

