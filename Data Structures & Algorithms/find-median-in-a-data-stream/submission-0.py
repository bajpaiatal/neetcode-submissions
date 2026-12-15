import heapq
class MedianFinder:

    def __init__(self):
        self.mh = []
        self.mxh = []

    def addNum(self, num: int) -> None:
        heapq.heappush(self.mxh, -1*num)
        heapq.heappush(self.mh, -1*self.mxh[0])
        heapq.heappop(self.mxh)
        if len(self.mxh) < len(self.mh):
            heapq.heappush(self.mxh, -1*self.mh[0])
            heapq.heappop(self.mh)

    def findMedian(self) -> float:
        if not self.mh and not self.mxh:
            return -1
        if len(self.mxh) > len(self.mh):
            return float(-1*self.mxh[0])
        return float(self.mh[0] - self.mxh[0])/2