class LinkedList:
    
    def __init__(self):
        self.head = None
        self.tail = None
    
    def get(self, index: int) -> int:
        count = 0
        dummy = self.head

        while dummy:
            if count == index:
                return dummy.value
            dummy = dummy.next
            count += 1
        return -1
    
    def insertHead(self, val: int) -> None:
        newNode = Node(val)
        if(self.head):
            newNode.next = self.head
            self.head = newNode
        else:       
            self.head = newNode
            self.tail = newNode
        
    def insertTail(self, val: int) -> None:
        newNode = Node(val)
        if not self.head:
            self.head = newNode
            self.tail = newNode
        else:
            self.tail.next = newNode
            self.tail = newNode

    def remove(self, index: int) -> bool:

        if not self.head:
            return False

        if index == 0 :
            self.head = self.head.next
            if not self.head:
                self.tail = None
            return True
        
        else:
            curr = self.head
            count = 0 

            for _ in range(index-1):
                if not curr.next:
                    return False
                curr = curr.next
             
            # Target doesn't exist
            if not curr.next:
                return False

            #Remove target
            if curr.next == self.tail:
                self.tail = curr
            curr.next = curr.next.next

            return True

    def getValues(self) -> List[int]:
        result = []
        dummy = self.head
        while dummy:
            result.append(dummy.value)
            dummy = dummy.next
        return result

class Node:

    def __init__(self, value):
        self.value = value
        self.next = None      
