# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNodes(self, head: Optional[ListNode]) -> Optional[ListNode]:
        arr = []
        cur = head
        while cur:
            arr.append(cur.val)
            cur = cur.next
        
        stack = []
        for x in reversed(arr):
            if not stack or x >= stack[-1]:
                stack.append(x)

        dummy = ListNode(0)
        cur = dummy

        for x in reversed(stack):
            cur.next = ListNode(x)
            cur = cur.next

        return dummy.next