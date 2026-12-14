import heapq
class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        if not stones:
            return 0
        hq = [-1*i for i in stones]
        heapq.heapify(hq)
        while len(hq)>1:
            st1 = -1*heapq.heappop(hq)
            st2 = -1*heapq.heappop(hq)
            if st1==st2:
                continue
            heapq.heappush(hq, -1*abs(st1-st2))
        if not hq:
            return 0
        return -1*hq[0]