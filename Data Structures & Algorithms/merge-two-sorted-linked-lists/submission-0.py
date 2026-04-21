# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

# class Node:
#     def __init__(self,data):
#         self.data = data
#         self.next =  None
class Solution:

    def __init__(self):
        self.head = None
    
    def insert(self, val):

        if(not self.head):
            self.head = ListNode(val)
        
        else:
            cur = self.head
            while(cur and cur.next):
                cur = cur.next
            cur.next = ListNode(val)

    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:

        p1 = list1
        p2 = list2

        while(p1) and (p2):

            if(p1.val >= p2.val):
                self.insert(p2.val)
                p2 = p2.next
            else:
                self.insert(p1.val)
                p1 = p1.next
        
        while(p1):
            self.insert(p1.val)
            p1 = p1.next
        
        while(p2):
            self.insert(p2.val)
            p2 = p2.next
        
        return self.head






        