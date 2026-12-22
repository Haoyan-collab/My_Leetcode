# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque
class CBTInserter:

    def __init__(self, root: TreeNode | None):
        self.root = root
        self.nodes = []
        q = deque()
        q.append(root)
        while q:
            cur = q.popleft()
            self.nodes.append(cur)
            if cur.left:
                q.append(cur.left)
            if cur.right:
                q.append(cur.right)

    def insert(self, val: int) -> int:
        idx = len(self.nodes)
        pidx = (idx-1)//2
        n = TreeNode(val)
        if idx%2!=0:
            self.nodes[pidx].left = n
        else:
            self.nodes[pidx].right = n
        self.nodes.append(n)
        return self.nodes[pidx].val


    def get_root(self) -> TreeNode | None:
        return self.root


# Your CBTInserter object will be instantiated and called as such:
# obj = CBTInserter(root)
# param_1 = obj.insert(val)
# param_2 = obj.get_root()