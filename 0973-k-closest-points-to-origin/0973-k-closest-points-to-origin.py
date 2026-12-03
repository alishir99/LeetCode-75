class Solution:
    def kClosest(self, points: list[list[int]], k: int) -> list[list[int]]:
        heap = []
        for p in points: 
            dist = p[0]**2+p[1]**2
            heapq.heappush(heap, (-dist, p))
            if len(heap)>k: 
                heapq.heappop(heap)
        return [p for dist, p in heap][:k]
