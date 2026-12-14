import heapq
class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        hq = []
        for i in range(min(k, len(nums))):
            hq.append(nums[i])
        heapq.heapify(hq)
        for i in range(k, len(nums)):
            heapq.heappush(hq, nums[i])
            heapq.heappop(hq)
        return hq[0]