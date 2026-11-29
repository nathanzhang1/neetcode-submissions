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

        q = collections.deque([root])
        out = []

        while q:
            qLen = len(q)
            for i in range(qLen):
                node = q.popleft()

                if i == qLen - 1:
                    out.append(node.val)
                
                if node.left: q.append(node.left)
                if node.right: q.append(node.right)

        return out                


# Level order traversal, add last node in queue on each level to output