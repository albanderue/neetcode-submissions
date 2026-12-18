# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        n = 0
        cur1 = head
        while cur1:
            n += 1
            cur1 = cur1.next
        t = 0
        liste = []
        while t < n:
            cur1 = head
            if t%2 == 0:
                j = 0
                while j < t//2:
                    cur1 = cur1.next
                    j += 1
                liste.append(cur1)
                t += 1
            else:
                i = 0
                while i < n-t//2-1:
                    i += 1
                    cur1 = cur1.next
                liste.append(cur1)
                t += 1
        for i in range(len(liste) - 1):
            liste[i].next = liste[i + 1]
        liste[-1].next = None
