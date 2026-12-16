# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        before = None
        Current = head
        while Current:
            suivant_temporaire = Current.next
            Current.next = before
            before = Current
            Current = suivant_temporaire
        return before

        