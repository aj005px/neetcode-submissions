# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeInBetween(self, list1: Optional[ListNode], a: int, b: int, list2: Optional[ListNode]) -> Optional[ListNode]:
        l=[]
        cur = list1
        while cur:
            l.append(cur)
            cur = cur.next
        l[a-1].next = list2

        cur = list2
        while cur.next:
            cur = cur.next
        
        cur.next = l[b+1]
        return list1
        
    
        
