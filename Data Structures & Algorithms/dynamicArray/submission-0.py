class DynamicArray:
    
    def __init__(self, capacity: int):
        self.capacity = capacity
        self.array = [0] * capacity
        self.count = 0


    def get(self, i: int) -> int:
        return self.array[i]

    def set(self, i: int, n: int) -> None:
        length = self.getSize()
        if i < length:
            self.array[i] = n


    def pushback(self, n: int) -> None:

        #check size of element equals capacity
        if self.getSize() == self.getCapacity():
            self.resize()
        self.array[self.count] = n
        self.count += 1
         


    def popback(self) -> int:
        if self.count > 0:
            self.count -= 1
            return self.array[self.count]
        return None

    def resize(self) -> None:
        new_capacity = self.capacity * 2
        new_array = [0] * new_capacity
        
        for i in range(self.count):
            new_array[i] = self.array[i]

        self.array = new_array
        self.capacity = new_capacity

    def getSize(self) -> int:
        return self.count
        
    
    def getCapacity(self) -> int:
        return self.capacity
