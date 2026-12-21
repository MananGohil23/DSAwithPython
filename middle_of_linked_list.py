# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def middleNode(self, head: ListNode | None) -> ListNode | None:
        n = self.findLength(head)
        if n % 2 == 0:
            mid = n // 2 + 1
        else:
            mid = (n // 2) + 1

        dummy = ListNode(0, head)
        while dummy and dummy.next is not None:
            for i in range(mid):
                dummy = dummy.next
            return dummy

    def findLength(self, head):
        length = 0
        curr = head
        while curr is not None:
            curr = curr.next
            length += 1
        return length
