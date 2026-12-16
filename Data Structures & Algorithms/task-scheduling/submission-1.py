from collections import deque
import heapq
class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        if not tasks:
            return 0
        freq = {}
        for c in tasks:
            freq[c] = freq.get(c, 0) + 1
        hq = [(-1*y, x) for x,y in freq.items()]
        heapq.heapify(hq)
        q = deque()
        time = 0
        while len(hq) or len(q):
            if q and q[0][2]==time+1:
                f, c, t = q.popleft()
                heapq.heappush(hq, (f, c))
            if not hq and q:
                f, c, t = q.popleft()
                time = t
            else:
                f, c = heapq.heappop(hq)
                time += 1
            if f+1!=0:
                q.append((f+1, c, time+n+1))
        return time