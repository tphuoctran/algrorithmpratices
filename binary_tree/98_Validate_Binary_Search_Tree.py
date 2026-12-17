'''
Given the root of a binary tree, determine if it is a valid binary search tree (BST).

A valid BST is defined as follows:

The left subtree of a node contains only nodes with keys strictly less than the node's key.
The right subtree of a node contains only nodes with keys strictly greater than the node's key.
Both the left and right subtrees must also be binary search trees.
 

Example 1:


Input: root = [2,1,3]
Output: true
Example 2:


Input: root = [5,1,4,null,null,3,6]
Output: false
Explanation: The root node's value is 5 but its right child's value is 4.
 

Constraints:

The number of nodes in the tree is in the range [1, 10^4].
-231 <= Node.val <= 231 - 1
'''
'''
Intuition
    every node must fit within a valid value range decided by all its ancestors.

    For the root, the allowed range is (-∞, +∞).
    When you go left, the node’s value must be less than the parent, so the upper bound becomes smaller.
    When you go right, the node’s value must be greater than the parent, so the lower bound becomes larger.
    As we move down the tree, we keep tightening these bounds.
    If any node violates its allowed range → the tree is not a BST.

    This checks all BST rules efficiently in one DFS pass.
Approach
    Start DFS from the root with the initial valid range (-∞, +∞).

    For each node:
        If node.val is not strictly between (left, right) → return false.
    
    Recursively:
        Validate the left subtree with updated range (left, node.val).
        Validate the right subtree with updated range (node.val, right).
    
    If all nodes satisfy their ranges → it is a valid BST.
'''
from helper_modules.TreeNode import TreeNode
from helper_modules.Helper_Binary_Tree import build_binary_tree, print_binary_tree_visually, binary_tree_to_list


class Solution:
    def isValidBST(self, root: TreeNode | None) -> bool:
        #Define a DFS helper fnc
        def isValid(node, left_val, right_val):
            if not node:
                return True
            if not (left_val < node.val < right_val):
                return False

            return isValid(node.left, left_val, node.val) and isValid(
                node.right, node.val, right_val
            )

        return isValid(root, float("-inf"), float("inf"))

    def isValidBST(self, root: TreeNode | None) -> bool:
        if not root:
            return True

        queue = list()
        queue.append((root, float("-inf"), float("inf")))

        while queue:
            node, left, right = queue.pop(0)

            if not (left < node.val < right):
                return False
            if node.left:
                queue.append((node.left, left, node.val))
            if node.right:
                queue.append((node.right, node.val, right))

        return True
        
