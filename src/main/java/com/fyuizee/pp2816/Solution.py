# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
from typing import Optional

from main.java.com.fyuizee.pp86.Solution import ListNode


class Solution:
    def doubleIt(self, head: Optional[ListNode]) -> Optional[ListNode]:
        res = ListNode()
        dummy = res
        carry = 0

        while head:
            val = head.val
            new_val = (val * 2) + carry
            carry = new_val // 10
            dummy.next = ListNode(new_val % 10)

            dummy = dummy.next
            head = head.next

        if carry != 0:
            dummy.next = ListNode(carry)

        return res.next

if __name__ == '__main__':
    sol = Solution()
    sol.doubleIt(head=ListNode(1, ListNode(8, ListNode(9))))