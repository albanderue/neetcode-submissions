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
        while cur1 and cur2:
            a, b = cur1.val, cur2.val
            somme = (a+b+dozen)%10
            output.append(somme)
            dozen = (a+b+dozen)//10
            cur1 = cur1.next
            cur2 = cur2.next
        while cur1:
            somme = (cur1.val+dozen)%10
            output.append(somme)
            dozen = (cur1.val+dozen)//10
            cur1 = cur1.next
        while cur2:
            somme = (cur2.val+dozen)%10
            output.append(somme)
            dozen = (cur2.val+dozen)//10
            cur2 = cur2.next
        if dozen != 0:
            output.append(dozen)
        dummy = ListNode()
        tail = dummy
        for i in output:
            tail.next = ListNode(i)
            tail = tail.next
        return dummy.next