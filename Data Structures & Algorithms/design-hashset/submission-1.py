class MyHashSet:

    def __init__(self):
        self.array = [-1 * 20]
        

    def add(self, key: int) -> None:
        if key > len(self.array) - 1:
            size = len(self.array) - 1
            while size < 2 * key:
                self.array.append(-1)
                size = len(self.array) - 1

        self.array[key] = key
        

    def remove(self, key: int) -> None:
        if key < len(self.array) and self.array[key] == key:
            self.array[key] = -1
        

    def contains(self, key: int) -> bool:
        if key < len(self.array) and self.array[key] == key:
            return True
        return False
        


# Your MyHashSet object will be instantiated and called as such:
# obj = MyHashSet()
# obj.add(key)
# obj.remove(key)
# param_3 = obj.contains(key)