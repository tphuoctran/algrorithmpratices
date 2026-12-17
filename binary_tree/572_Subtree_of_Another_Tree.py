'''
Given the roots of two binary trees root and subRoot, return true if there is a subtree of root with the same structure and node values of subRoot and false otherwise.

A subtree of a binary tree tree is a tree that consists of a node in tree and all of this node's descendants. The tree tree could also be considered as a subtree of itself.

Example 1:
Input: root = [3,4,5,1,2], subRoot = [4,1,2]
Output: true

Example 2:
Input: root = [3,4,5,1,2,null,null,null,null,0], subRoot = [4,1,2]
Output: false
 
Constraints:

The number of nodes in the root tree is in the range [1, 2000].
The number of nodes in the subRoot tree is in the range [1, 1000].
-104 <= root.val <= 104
-104 <= subRoot.val <= 104
'''
'''
Approach
1. Walk through every node of the main tree (root) using DFS.
2. At each node, check if the subtree starting here is exactly the same as subRoot.

So for every node in the big tree:

If its value matches subRoot's root, we compare both subtrees fully.
If they are identical, subRoot is a subtree.
Otherwise, continue searching on the left and right children.

Algo:

1 If subRoot is empty → return true (empty tree is always a subtree).
2 If root is empty but subRoot is not → return false.
3 At the current root node:
    If sameTree(root, subRoot) is true, return true.
4 Recursively check:
    isSubtree(root.left, subRoot)
    isSubtree(root.right, subRoot)
5 Return true if either side returns true.
'''
from helper_modules.TreeNode import TreeNode
from helper_modules.Helper_Binary_Tree import build_binary_tree, print_binary_tree_visually, binary_tree_to_list

def isSubtree(self, root: TreeNode | None, subRoot: TreeNode | None) -> bool:
    if not subRoot:
        return True

    if not root:
        return False

    if isSameTree_DFS(root, subRoot):
        return True

    return (isSubtree(root.left, subRoot) or
            isSubtree(root.right, subRoot))

def isSameTree_DFS(self, p: TreeNode | None, q: TreeNode | None) -> bool:
    if p is None and q is None:
        return True

    if p is None or q is None:
        return False

    stack = list()
    stack.append((p, q))

    while stack:
        node_p, node_q = stack.pop()

        if not node_p and not node_q:
            continue
        if node_p is None or node_q is None or node_p.val != node_q.val:
            return False

        stack.append((node_p.right, node_q.right))
        stack.append((node_p.left, node_q.left))

    return True