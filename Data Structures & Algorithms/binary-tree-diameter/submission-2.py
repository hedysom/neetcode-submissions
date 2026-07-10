# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        self.res = 0
    
        def tree_height(root):
            if root is None:
                    return 0
            
            left_height = tree_height(root.left)
            right_height = tree_height(root.right)

            self.res = max(self.res, left_height + right_height)
        
            return 1 + max(left_height, right_height)
        
        tree_height(root)
        return self.res