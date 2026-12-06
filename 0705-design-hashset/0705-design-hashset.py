class MyHashSet:

    def __init__(self):
        self.set = [[] for _ in range(1000)]

    def add(self, key: int) -> None:
        buckets = self.set[key%1000]
        for i in buckets: 
            if i == key: 
                return 
        buckets.append(key)

    def remove(self, key: int) -> None:
        buckets = self.set[key%1000]
        for i in buckets: 
            if i == key: 
                buckets.remove(key)
            

    def contains(self, key: int) -> bool:
        buckets = self.set[key%1000]
        for i in buckets: 
            if i == key: 
                return True 
        return False 


# Your MyHashSet object will be instantiated and called as such:
# obj = MyHashSet()
# obj.add(key)
# obj.remove(key)
# param_3 = obj.contains(key)