class MyHashMap:

    def __init__(self):
        self.arr = [[] for _ in range(1000)]

    def put(self, key: int, value: int) -> None:
        buckets = self.arr[key%1000]
        for pair in buckets: 
            if pair[0] == key:
                pair[1] = value 
                return 
        buckets.append([key, value])

    def get(self, key: int) -> int:
        buckets = self.arr[key%1000]
        for pair in buckets: 
            if pair[0] == key: 
                return pair[1] 
        return -1

    def remove(self, key: int) -> None:
        buckets = self.arr[key%1000]
        for pair in buckets: 
            if pair[0]==key:
                buckets.remove(pair)
                break 


# Your MyHashMap object will be instantiated and called as such:
# obj = MyHashMap()
# obj.put(key,value)
# param_2 = obj.get(key)
# obj.remove(key)