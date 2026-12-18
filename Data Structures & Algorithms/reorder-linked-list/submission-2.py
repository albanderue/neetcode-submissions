# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        cur1 = head
        left, right = 0, 0
        liste = []
        while cur1:
            right += 1
            liste.append(cur1)
            cur1 = cur1.next
        new_liste = []
        t = 0
        while left <= right:
            if t%2 == 0:
                new_liste.append(liste[left])
                left+=1
                t+=1
            else:
                new_liste.append(liste[right-1])
                right -= 1
                t+=1
        for i in range(len(new_liste) - 1):
            new_liste[i].next = new_liste[i + 1]
        new_liste[-1].next = None
