# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def isPalindrome(self, head: ListNode | None) -> bool:
        n = self.findLength(head)

        if n==1:
            return True

        if n % 2 == 0:
            mid = n / 2
        else:
            mid = (n // 2) + 1

        head2 = self.findNodeAtPos(head, mid)
        prev = self.findNodeAtPos(head, mid - 1)

        self.reverse(head2, prev)
        f = head
        s = prev.next

        while f is not None and s is not None:
            if f.val != s.val:
                return False
            f = f.next
            s = s.next

        return True

    def findLength(self, head):
        length = 0
        curr = head
        while curr is not None:
            curr = curr.next
            length += 1
        return length

    def findNodeAtPos(self, head, pos):
        count = 0
        curr = head
        while count < pos:
            count += 1
            curr = curr.next
        return curr

    def reverse(self, head, prev):
        a = head
        b = head.next
        while a is not None and b is not None:
            temp = b.next
            b.next = a
            a = b
            b = temp
        head.next = None
        prev.next = a
