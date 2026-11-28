import heapq
class KthLargest:

    def __init__(self, k: int, nums: List[int]):
        self.hq = []
        self.k = k
        for i in range(min(k, len(nums))):
            self.hq.append(nums[i])
        heapq.heapify(self.hq)
        if len(nums)<=k:
            return
        for i in range(k, len(nums)):
            heapq.heappush(self.hq, nums[i])
            heapq.heappop(self.hq)

    def add(self, val: int) -> int:
        heapq.heappush(self.hq, val)
        if len(self.hq) > self.k:
            heapq.heappop(self.hq)
        return self.hq[0]
