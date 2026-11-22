class Solution:
    def addTwoNumbers(self, l1: ListNode | None, l2: ListNode | None, c: int = 0) -> ListNode | None:
        if not (l1 or l2 or c): return None
        c, val = divmod((l1.val if l1 else 0) + (l2.val if l2 else 0) + c, 10)
        return ListNode(val, self.addTwoNumbers(l1.next if l1 else None, l2.next if l2 else None, c))