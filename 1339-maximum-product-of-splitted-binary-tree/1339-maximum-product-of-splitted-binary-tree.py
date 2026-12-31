# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def maxProduct(self, root: TreeNode | None) -> int:
        sums = []
        def dfs(node):
            nonlocal sums
            if not node:
                return 0
            l_sm = dfs(node.left)
            r_sm = dfs(node.right)
            sm = l_sm+r_sm+node.val
            sums.append(sm)
            return sm
        
        total = dfs(root)
        ans = 0
        for s in sums:
            ans = max(ans,s*(total-s))
        
        return ans%(10**9 + 7)
