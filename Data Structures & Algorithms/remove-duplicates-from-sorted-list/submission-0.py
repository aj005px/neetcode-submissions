# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def deleteDuplicates(self, head: Optional[ListNode]) -> Optional[ListNode]:
        seen = set()
        dummy = ListNode(-1,head)
        cur = dummy

        while cur.next:
            if cur.next.val not in seen:
                seen.add(cur.next.val)
                cur = cur.next
            else :
                cur.next = cur.next.next
        
        return dummy.next