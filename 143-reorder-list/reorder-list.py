class Solution:
    def reorderList(self, head: ListNode | None) -> None:
        if not head or not head.next:
            return

        slow, fast = head, head.next
        while fast and fast.next:
            slow, fast = slow.next, fast.next.next

        curr = slow.next
        prev = slow.next = None
        while curr:
            curr.next, prev, curr = prev, curr, curr.next

        first, second = head, prev
        while second:
            t1, t2 = first.next, second.next
            first.next, second.next = second, t1
            first, second = t1, t2