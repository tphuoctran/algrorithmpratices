'''
Given a binary search tree (BST), find the lowest common ancestor (LCA) node of two given nodes in the BST.

According to the definition of LCA on Wikipedia: “The lowest common ancestor is defined between two nodes p and q as the lowest node in T that has both p and q as descendants (where we allow a node to be a descendant of itself).”


Example 1:
Input: root = [6,2,8,0,4,7,9,null,null,3,5], p = 2, q = 8
Output: 6
Explanation: The LCA of nodes 2 and 8 is 6.

Example 2:
Input: root = [6,2,8,0,4,7,9,null,null,3,5], p = 2, q = 4
Output: 2
Explanation: The LCA of nodes 2 and 4 is 2, since a node can be a descendant of itself according to the LCA definition.

Example 3:
Input: root = [2,1], p = 2, q = 1
Output: 2


Constraints:

The number of nodes in the tree is in the range [2, 105].
-109 <= Node.val <= 109
All Node.val are unique.
p != q
p and q will exist in the BST.
'''
'''
This is the iterative version of finding the Lowest Common Ancestor (LCA) in a Binary Search Tree (BST).
Because a BST is ordered:

Left subtree < node < right subtree
We can decide where both nodes lie just by comparing values.

If p and q are both greater than the current node -> move right.
If they are both smaller -> move left.
If they split (one on each side) or one equals the current node ->
current node is the LCA, because it's the first node where their paths diverge.
This avoids recursion and simply walks down the tree until the split point is found.

Algorithm
1.Set cur = root.
2.While cur is not null:
    If p.val and q.val are both greater than cur.val -> go right.
    Else if both are smaller -> go left.
    Otherwise:
    You've found the first node where their paths separate -> return cur (the LCA).
3.Return null if tree is empty (should not happen for valid input).
'''
from helper_modules.TreeNode import TreeNode
from helper_modules.Helper_Binary_Tree import build_binary_tree, print_binary_tree_visually, binary_tree_to_list

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        cur = root

        while cur:
            if p.val > cur.val and q.val > cur.val:
                cur = cur.right
            elif p.val < cur.val and q.val < cur.val:
                cur = cur.left
            else:
                return cur
        return None

nums = [6,2,8,0,4,7,9,None,None,3,5]
#nums = [3]

root = build_binary_tree(nums)

print(binary_tree_to_list(root))
print_binary_tree_visually(root)
p = TreeNode(2, None)
q = TreeNode(8, None)
print(Solution.lowestCommonAncestor(None,root, p, q).val)