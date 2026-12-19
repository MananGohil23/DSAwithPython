# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseList(self, head: ListNode | None) -> ListNode | None:
        prev = None
        cur = head

        while cur:
            nxt = cur.next   # save the rest before breaking the link
            cur.next = prev  # reverse the arrow
            prev = cur       # prev is the new head of the reversed part
            cur = nxt        # move on to the unprocessed rest

        return prev
