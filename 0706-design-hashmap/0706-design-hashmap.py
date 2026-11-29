class MyHashMap:

    def __init__(self):
        self.arr = [[] for _ in range(1000)]

    def put(self, key: int, value: int) -> None:
        bucket = self.arr[key%1000]
        for pair in bucket: 
            if key == pair[0]:
                pair[1] = value
                return 
        bucket.append([key, value])

    def get(self, key: int) -> int:
        bucket = self.arr[key%1000]
        for pair in bucket: 
            if key == pair[0]: return pair[1]
        return -1

    def remove(self, key: int) -> None:
        bucket = self.arr[key%1000]
        for pair in bucket:
            if key == pair[0]: 
                bucket.remove(pair)
                break


# Your MyHashMap object will be instantiated and called as such:
# obj = MyHashMap()
# obj.put(key,value)
# param_2 = obj.get(key)
# obj.remove(key)