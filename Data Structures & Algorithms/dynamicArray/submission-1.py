class DynamicArray:
    
    def __init__(self, capacity: int):
        self.array = [0] * capacity
        self.lastPos = 0
        self.capacity = capacity

    def get(self, i: int) -> int:
        return self.array[i] # O(1)

    def set(self, i: int, n: int) -> None:
        self.array[i] = n
        
    def pushback(self, n: int) -> None:

        if self.capacity == self.getSize():
            self.resize()
        self.array[self.lastPos] = n
        self.lastPos += 1

    def popback(self) -> int:

        self.lastPos -= 1
        value = self.array[self.lastPos] #O(1)
        self.array[self.lastPos] = 0
        return value
 
    def resize(self) -> None:
        newArr = [0]* (2*self.capacity)

        for idx, num in enumerate(self.array):
            newArr[idx] = num
        self.array = newArr
        self.capacity = len(self.array)


    def getSize(self) -> int:
        return self.lastPos
         
    def getCapacity(self) -> int:
        return self.capacity
