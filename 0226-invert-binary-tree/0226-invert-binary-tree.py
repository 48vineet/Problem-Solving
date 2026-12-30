# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def invertTree(self, root: TreeNode | None) -> TreeNode | None:
        if not root:
            return root

        def rec(node):
            if not node:
                return
            
            node.left , node.right = node.right , node.left
            rec(node.left)
            rec(node.right)

        rec(root)
        return root
        
        



        