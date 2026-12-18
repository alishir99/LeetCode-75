class Solution:
    def leastInterval(self, tasks: list[str], n: int) -> int:
        count = collections.Counter(tasks)
        heap = [-x for x in count.values()]
        heapq.heapify(heap)
        q = collections.deque()
        time = 0
        while heap or q: 
            time +=1 
            if q and q[0][1] == time: 
                heapq.heappush(heap, q.popleft()[0])
            if heap: 
                c = heapq.heappop(heap)
                c +=1
                if c!=0: 
                    
                    q.append((c, time+n+1))
        return time

     
