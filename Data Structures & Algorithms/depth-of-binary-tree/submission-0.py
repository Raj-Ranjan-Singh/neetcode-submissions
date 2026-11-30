# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def traverse_tree(self, node, c=0):
        if not node:
            return c
        c+=1
        left_d=self.traverse_tree(node.left,c)
        right_d=self.traverse_tree(node.right,c)
        return max(left_d,right_d)

    def maxDepth(self, root: Optional[TreeNode]) -> int:
        return self.traverse_tree(root)