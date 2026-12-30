class DynamicArray:
    
    def __init__(self, capacity: int):
        self.arr = [None for _ in range (capacity)]
        self.capacity = capacity

    def get(self, i: int) -> int:
        print(self.arr[i])
        print(self.arr)
        return self.arr[i]

    def set(self, i: int, n: int) -> None:
        print(i, self.arr)
        self.arr[i] = n

    def pushback(self, n: int) -> None:
        for i in range(len(self.arr)):
            if self.arr[i] is None:
                self.arr[i] = n
                print(f"middle of pushback, arr is {self.arr}")
                return
        current_size = len(self.arr)
        self.resize()
        self.set(current_size, n)
        print(f"at the end of pushback, arr is {self.arr}")
      

    def popback(self) -> int:
        print("in popback")
        for i in range(len(self.arr) - 1, -1, -1):
            print(self.arr[i])
            if self.arr[i] is not None:
                num = self.arr[i]
                self.set(i, None)
                print("sfadf")
                return num



    def resize(self) -> None:
        self.arr.extend([None for _ in range (self.capacity)])
        self.capacity *= 2
        print(f"after resizing, arr is {self.arr}")

    def getSize(self) -> int:
        size = 0
        for e in self.arr:
            if e is not None:
                size += 1
        return size
    
    def getCapacity(self) -> int:
        return self.capacity
