class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = {}

        for n in nums:
            count[n] = 1 + count.get(n ,0)

        heap = []
        for n in count.keys():
            heapq.heappush_max(heap, (count[n], n))

        result = []
        for i in range(k):
            result.append(heapq.heappop_max(heap)[1])

        return result
        