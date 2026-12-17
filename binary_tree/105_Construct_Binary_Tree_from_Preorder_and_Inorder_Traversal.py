'''
Given two integer arrays preorder and inorder where preorder is the preorder traversal of a binary tree and inorder is the inorder traversal of the same tree, construct and return the binary tree.

Example 1:
Input: preorder = [3,9,20,15,7], inorder = [9,3,15,20,7]
Output: [3,9,20,null,null,15,7]

Example 2:
Input: preorder = [-1], inorder = [-1]
Output: [-1]
 

Constraints:

1 <= preorder.length <= 3000
inorder.length == preorder.length
-3000 <= preorder[i], inorder[i] <= 3000
preorder and inorder consist of unique values.
Each value of inorder also appears in preorder.
preorder is guaranteed to be the preorder traversal of the tree.
inorder is guaranteed to be the inorder traversal of the tree.
'''
'''
Intuition
preorder : root -> left -> right
inorder : left -> root -> right

Algorithm
https://leetcode.com/problems/construct-binary-tree-from-preorder-and-inorder-traversal/solutions/6744135/video-2-solutions-with-on2-and-on-time-b-xdpe
'''
from helper_modules.TreeNode import TreeNode
from helper_modules.Helper_Binary_Tree import build_binary_tree, print_binary_tree_visually, binary_tree_to_list
from collections import deque

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
    
        mapping = {}

        for i in range(len(inorder)):
            mapping[inorder[i]] = i
        
        preorder = deque(preorder)

        def build(start, end):
            if start > end: return None

            root = TreeNode(preorder.popleft())
            mid = mapping[root.val]

            root.left = build(start, mid - 1)
            root.right = build(mid + 1, end)

            return root

        return build(0, len(preorder) - 1)

preorder = [3,9,20,15,7]
inorder = [9,3,15,20,7]

root = Solution.buildTree(None, preorder, inorder)
print(binary_tree_to_list(root))
print_binary_tree_visually(root)