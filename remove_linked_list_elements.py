# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def removeElements(self, head: ListNode | None, val: int) -> ListNode | None:
        dummy = ListNode(0, head)
        prev = dummy

        while prev.next:
            if prev.next.val == val:
                prev.next = prev.next.next  # skip the node, stay on prev
            else:
                prev = prev.next

        return dummy.next
