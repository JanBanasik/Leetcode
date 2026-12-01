# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def findDistance(self, root: TreeNode | None, p: int, q: int) -> int:
        result = 0

        def dfs(node):
            nonlocal result

            if not node:
                return -1
            
            left = dfs(node.left)
            right = dfs(node.right)
        
            if node.val in (p, q):
                if left != -1:
                    result = left + 1
                elif right != -1:
                    result = right + 1
                return 0
            
            if left != -1 and right != -1:
                result = left + right + 2
                return -1
            
            if left != -1:
                return left + 1
            
            if right != -1:
                return right + 1
            
            return -1
        dfs(root)
        return result


        
        