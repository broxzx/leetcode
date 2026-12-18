from typing import Optional

class Solution:
    def partition(self, head: Optional[ListNode], x: int) -> Optional[ListNode]:
        if not head:
            return None

        less, more = ListNode(), ListNode()
        dless, dmore = less, more

        while head:
            if head.val < x:
                dless.next = head
                dless = dless.next
            else:
                dmore.next = head
                dmore = dmore.next
            head = head.next

        dless.next = more.next
        dmore.next = None

        return less.next


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
