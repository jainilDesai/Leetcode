# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def maxPathSum(self, root: TreeNode | None) -> int:
        res = [root.val]

        def dfs(root):
            if not root:
                return 0
            
            leftSum = dfs(root.left)
            rightSum = dfs(root.right)
            leftSum = max(0, leftSum)
            rightSum = max(0, rightSum)

            res[0] = max(res[0], root.val + leftSum + rightSum)

            return root.val + max(leftSum, rightSum)
        
        dfs(root)
        return res[0]