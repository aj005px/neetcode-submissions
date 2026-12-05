# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def middleNode(self, head: Optional[ListNode]) -> Optional[ListNode]:
        middle = []

        cur = head

        while cur:
            middle.append(cur)
            cur = cur.next
        return middle[len(middle)// 2]