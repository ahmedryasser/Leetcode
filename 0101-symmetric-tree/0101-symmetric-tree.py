# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isSymmetric(self, root: TreeNode | None) -> bool:
        def mirror(c1,c2):
            if not c1 and not c2:
                return True
            if not c1 or not c2:
                return False
            
            return c1.val == c2.val and mirror(c1.left,c2.right) and mirror(c1.right,c2.left)
            
        
        return mirror(root,root)
