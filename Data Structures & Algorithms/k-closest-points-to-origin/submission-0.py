import heapq
import math
class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        if not points or not points[0]:
            return []
        hq = []
        for i in range(min(k, len(points))):
            dist = math.sqrt(points[i][0]**2+points[i][1]**2)
            hq.append([-1*dist, i])
        heapq.heapify(hq)
        for i in range(k, len(points)):
            dist = math.sqrt(points[i][0]**2+points[i][1]**2)
            heapq.heappush(hq, [-1*dist, i])
            heapq.heappop(hq)
        res = []
        for val in hq:
            res.append(points[val[1]])
        return res