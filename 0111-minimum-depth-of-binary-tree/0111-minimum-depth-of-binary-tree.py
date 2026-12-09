from collections import deque
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def minDepth(self, root: TreeNode | None) -> int:
        queue = deque()
        if root: queue.append((root,1))
        while queue:
            node,h = queue.popleft()
            if not node.left and not node.right:
                return h
            if node.left:
                queue.append((node.left,h+1))
            if node.right:
                queue.append((node.right,h+1))
        return 0