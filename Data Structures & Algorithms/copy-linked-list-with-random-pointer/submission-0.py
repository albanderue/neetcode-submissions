"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        dic = {}
        liste = []
        cur = head
        while cur:
            dic[cur] = Node(cur.val)
            cur = cur.next
        dic[None] = None
        for cle in dic:
            if not cle:
                break
            dic[cle].next = dic[cle.next]
            dic[cle].random = dic[cle.random]
        return dic[head]
