# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        def maxDepth(root1: Optional[TreeNode]) -> int:
            if not root1:
                return 0
            if not root1.left and not root1.right:
                return 1
            return max(1 + maxDepth(root1.right), 1 + maxDepth(root1.left)) 
        
        if not root:
            return True
        if not root.right and not root.left:
            return True
        l,r = 0,0
        if root.left:
            l = maxDepth(root.left)
        if root.right:
            r = maxDepth(root.right)
        if abs(l-r) > 1:
            return False
        return self.isBalanced(root.right) and self.isBalanced(root.left)