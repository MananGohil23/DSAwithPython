# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def deleteDuplicates(self, head: ListNode | None) -> ListNode | None:
        dummy = ListNode(0, head)
        prev = dummy

        while prev.next:
            cur = prev.next
            # Walk to the last node of this equal-value group.
            while cur.next and cur.next.val == cur.val:
                cur = cur.next

            if cur == prev.next:
                prev = prev.next          # single occurrence: keep it
            else:
                prev.next = cur.next      # duplicate group: drop it all

        return dummy.next
