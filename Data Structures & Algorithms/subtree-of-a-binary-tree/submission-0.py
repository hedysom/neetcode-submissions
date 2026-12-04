# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        def areEqual(node1, node2):
            if not node1 and not node2:
                return True
            if (node1.left and not node2.left) or (not node1.left and node2.left):
                return False
            if (node1.right and not node2.right) or (not node1.right and node2.right):
                return False
            if node1.val != node2.val:
                return False
            return areEqual(node1.left, node2.left) and areEqual(node1.right, node2.right)
        
        def dfs(node):
            if not node:
                return False
            if areEqual(node, subRoot):
                return True
            return dfs(node.left) or dfs(node.right)
        return dfs(root)