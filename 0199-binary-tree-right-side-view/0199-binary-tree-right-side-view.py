# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def rightSideView(self, root: TreeNode | None) -> list[int]:
        if not root:
            return []
        res, q = [], deque([root])

        while q:
            size = len(q)
            for i in range(size):
                node = q.popleft()
                # if last node of this level → visible
                if i == size - 1:
                    res.append(node.val)
                # push children
                if node.left:
                    q.append(node.left)
                if node.right:
                    q.append(node.right)
        return res