# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def sortedArrayToBST(self, nums: list[int]) -> TreeNode | None:
        n = len(nums)

        def buildBST(left, right):
            if left > right or right < left:
                return None
            
            m = (left + right) // 2
            root = TreeNode(val=nums[m])
            root.left = buildBST(left, m-1)
            root.right = buildBST(m+1, right)
            
            return root

        return buildBST(0, n-1)


# Divide and conquer
# Start with left = 0, right = n-1, m = (l+r) // 2
# Set aside m = root
# Build left subtree: r = m-1
# Build right subtree: l = m+1
# Base case: 