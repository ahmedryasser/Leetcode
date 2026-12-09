# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def minDepth(self, root: TreeNode | None) -> int:
        def height(node):
            if not node:
                return 0
            left = height(node.left)
            right = height(node.right)
            if left>0 and right>0:
                return 1+ min(left,right) 
            else:
                return 1 + right if left == 0 else 1+left
        
        return height(root)