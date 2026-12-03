class Twitter:

    def __init__(self):
        self.time = 0
        self.userToFollowers = defaultdict(set)
        self.userToPosts = defaultdict(list)

    def postTweet(self, userId: int, tweetId: int) -> None:
        if tweetId not in self.userToPosts[userId]:
            self.time += 1
            self.userToPosts[userId].append([self.time, tweetId])
        

    def getNewsFeed(self, userId: int) -> List[int]:
        feed = self.userToPosts[userId].copy()
        for f in self.userToFollowers[userId]:
            temp =  self.userToPosts[f]
            feed += temp
            
        feed.sort(key=lambda x: x[0], reverse = True)
        return [p[1] for p in feed][:10]

        

    def follow(self, followerId: int, followeeId: int) -> None:
        if followerId != followeeId:
            self.userToFollowers[followerId].add(followeeId)
        

    def unfollow(self, followerId: int, followeeId: int) -> None:
        if followeeId in self.userToFollowers[followerId]:
            self.userToFollowers[followerId].discard(followeeId)
        

        
