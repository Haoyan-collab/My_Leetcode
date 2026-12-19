# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def deleteNode(self, root: TreeNode | None, key: int) -> TreeNode | None:
        node = None
        parent = None
        cur = root
        while cur and cur.val != key:
            parent = cur
            if cur.val < key:
                cur = cur.right
            else:
                cur = cur.left 
        
        if not cur:
            return root
        
        if cur.left and cur.right:
            sparent = cur
            s = cur.right
            while s.left:
                sparent = s
                s = s.left
            cur.val = s.val
            parent = sparent
            cur = s
        
        child = cur.left if cur.left else cur.right

        if parent == None:
            root = child
        else:
            if parent.left == cur:
                parent.left = child
            else:
                parent.right = child
        
        return root
