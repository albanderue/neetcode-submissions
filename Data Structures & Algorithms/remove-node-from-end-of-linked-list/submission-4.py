# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        liste = []
        cur = head
        while cur:
            liste.append(cur)
            cur = cur.next
        index = len(liste) - n
        liste.pop(index)
        if len(liste) == 0:
            return None
        elif index == 0:
            return liste[0]
        elif n == 1:
            liste[-1].next = None
        elif len(liste) == 1:
            liste[0]
        else:
            liste[index-1].next = liste[index]
        return liste[0]
        

