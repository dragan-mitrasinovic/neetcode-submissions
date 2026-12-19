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
        if not head:
            return None

        curr = head
        while curr:
            next = curr.next
            copy = Node(x = curr.val, next = curr.next, random = curr.random)
            curr.next = copy

            curr = copy.next
        
        curr = head
        while curr:
            node, copy = curr, curr.next
            copy.random = copy.random.next if copy.random else None

            curr = copy.next
        
        new_head = head.next
        curr = head
        while curr:
            node, copy = curr, curr.next
            node.next = copy.next
            copy.next = copy.next.next if copy.next else None

            curr = node.next
        
        return new_head

