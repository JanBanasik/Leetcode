# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None

class Solution:
    def lowestCommonAncestor(self, root: 'TreeNode', p: 'TreeNode', q: 'TreeNode') -> 'TreeNode':
        result = None

        def dfs(node):
            nonlocal result

            if not node:
                return 0
            
            left = dfs(node.left)
            right = dfs(node.right)

            count = left + right + (node == p or node == q)

            if count == 2 and result is None:
                result = node
            return count
        dfs(root)
        return result