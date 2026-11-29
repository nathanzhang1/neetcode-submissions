# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque
class Solution:
    def levelOrder(self, root: TreeNode | None) -> list[list[int]]:
        q = deque()
        out = []
        level = 0
        curLevelList = []

        if root:
            q.append((root, level))

        while q:
            node, curLevel = q.popleft()

            if curLevel != level:
                level += 1
                out.append(curLevelList)
                curLevelList = []
            
            curLevelList.append(node.val)
                
            if node.left:
                q.append((node.left, curLevel+1))
            if node.right:
                q.append((node.right, curLevel+1))
        
        if curLevelList:
            out.append(curLevelList)
        
        return out


# Use a queue: every time we pop a node, we push its left child then right child until queue empty
        