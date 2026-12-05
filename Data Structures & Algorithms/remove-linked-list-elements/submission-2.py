# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def removeElements(self, head: Optional[ListNode], val: int) -> Optional[ListNode]:
        cur = head
        ans = []
        while cur:
            if cur.val != val:
                ans.append(cur.val)
            cur = cur.next
        if not ans:
            return None
        
        res = ListNode(ans[0])
        cur = res
        for i in range(1,len(ans)):
            node = ListNode(ans[i])
            cur.next = node
            cur = cur.next
        return res

        