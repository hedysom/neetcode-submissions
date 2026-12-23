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
        nodesMap = { None : None }
        curr = head
        while curr:
            node = Node(curr.val)
            nodesMap[curr] = node
            curr = curr.next

        curr = head
        while curr:
            node = nodesMap[curr]
            node.random = nodesMap[curr.random]
            node.next = nodesMap[curr.next]
            curr = curr.next

        return nodesMap[head]