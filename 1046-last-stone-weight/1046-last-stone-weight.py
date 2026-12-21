class Solution:
    def lastStoneWeight(self, stones: list[int]) -> int:
        heap = [-x for x in stones]
        heapq.heapify(heap)
        while len(heap)>=2: 
            a = -1* heapq.heappop(heap)
            b = -1 * heapq.heappop(heap)
            diff = a-b 
            if diff >0:
                heapq.heappush(heap, -diff)
        return -heap[0] if heap else 0