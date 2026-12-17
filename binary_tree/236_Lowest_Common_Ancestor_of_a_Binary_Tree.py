'''
Given a binary tree, find the lowest common ancestor (LCA) of two given nodes in the tree.

According to the definition of LCA on Wikipedia: “The lowest common ancestor is defined between two nodes p and q as the lowest node in T that has both p and q as descendants (where we allow a node to be a descendant of itself).”


Example 1:
Input: root = [3,5,1,6,2,0,8,null,null,7,4], p = 5, q = 1
Output: 3
Explanation: The LCA of nodes 5 and 1 is 3.

Example 2:
Input: root = [3,5,1,6,2,0,8,null,null,7,4], p = 5, q = 4
Output: 5
Explanation: The LCA of nodes 5 and 4 is 5, since a node can be a descendant of itself according to the LCA definition.

Example 3:
Input: root = [1,2], p = 1, q = 2
Output: 1
 

Constraints:

The number of nodes in the tree is in the range [2, 105].
-109 <= Node.val <= 109
All Node.val are unique.
p != q
p and q will exist in the tree.
'''
'''
Intuition
BFS through all node in the three and keep track of ancestors
when visited p and q. stop
Then check p, q ancestors list until they slip

Algorithm

'''
from helper_modules.TreeNode import TreeNode
from helper_modules.Helper_Binary_Tree import build_binary_tree, print_binary_tree_visually, binary_tree_to_list
from collections import deque

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:

        queue = deque([(root, [root])])

        isVisitedAncestor_p = None
        isVisitedAncestor_q = None

        while queue:
            if isVisitedAncestor_p is not None and isVisitedAncestor_q is not None:
                break

            node, ancestor = queue.popleft()

            if node.val == p.val:
                isVisitedAncestor_p = ancestor[:]

            if node.val == q.val:
                isVisitedAncestor_q = ancestor[:]

            if node.left:
                queue.append(
                    (node.left, ancestor + [node.left])
                )

            if node.right:
                queue.append(
                        (node.right, ancestor + [node.right])
                    )
                
        # Walk down both paths together until they split
        result = None    
        for u, v in zip(isVisitedAncestor_p, isVisitedAncestor_q):
            if u.val == v.val:
                result = u
            else:
                break

        return result

    def lowestCommonAncestor_DFS_Bottom_Up(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:

        # Base case: empty node or we hit one of the target nodes
        if not root or root is p or root is q:
            return root

        # Ask left and right subtrees to search for p and q
        left = self.lowestCommonAncestor_DFS_Bottom_Up(root.left, p, q)
        right = self.lowestCommonAncestor_DFS_Bottom_Up(root.right, p, q)

        # Case 1: Both sides returned a node -> p and q split here, so root is the LCA
        if left and right:
            return root

        # Case 2: Only one side returned a node -> pass that result upward
        return left if left else right
    
nums = [3,5,1,6,2,0,8,None,None,7,4]
#nums = [3]

root = build_binary_tree(nums)

print(binary_tree_to_list(root))
print_binary_tree_visually(root)
p = TreeNode(5, None)
q = TreeNode(4, None)
print(Solution.lowestCommonAncestor(None,root, p, q).val)