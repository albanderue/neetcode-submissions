# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        cur1 = l1
        cur2 = l2
        output = []
        dozen = 0
        while cur1 or cur2:
            if cur1:
                a = cur1.val
                cur1 = cur1.next
            if cur2:
                b = cur2.val
                cur2 = cur2.next
            somme = (a+b+dozen)%10
            output.append(somme)
            dozen = (a+b+dozen)//10
            a, b = 0, 0
        if dozen != 0:
            output.append(dozen)
        dummy = ListNode()
        tail = dummy
        for i in output:
            tail.next = ListNode(i)
            tail = tail.next
        return dummy.next