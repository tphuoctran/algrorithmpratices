'''
Given the roots of two binary trees p and q, write a function to check if they are the same or not.

Two binary trees are considered the same if they are structurally identical, and the nodes have the same value.

Example 1:
Input: p = [1,2,3], q = [1,2,3]
Output: true

Example 2:
Input: p = [1,2], q = [1,null,2]
Output: false

Example 3:
Input: p = [1,2,1], q = [1,1,2]
Output: false
 

Constraints:

The number of nodes in both trees is in the range [0, 100].
-104 <= Node.val <= 104
'''
'''
Approach
use BFS on each tree, to check level by level, if any node and order different, return False
use DFS, add to stack a tuble(node's p, node's q)
'''
from helper_modules.TreeNode import TreeNode
from helper_modules.Helper_Binary_Tree import build_binary_tree, print_binary_tree_visually, binary_tree_to_list
def isSameTree_BFS(self, p: TreeNode | None, q: TreeNode | None) -> bool:
    if p is None and q is None:
            return True

    if p is None or q is None:
        return False

    queue_p = list()
    queue_q = list()
    queue_p.append(p)
    queue_q.append(q)

    while queue_p and queue_q:
        node_p = queue_p.pop(0)
        node_q = queue_q.pop(0)

        if node_p is None and node_q is None:
            continue

        if node_p is None or node_q is None or node_p.val != node_q.val:
            return False

        queue_p.append(node_p.left)
        queue_p.append(node_p.right)

        queue_q.append(node_q.left)
        queue_q.append(node_q.right)
    return True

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

p = [1,2,3]
q = [1,2,None]

root1 = build_binary_tree(p)
root2 = build_binary_tree(q)

print(binary_tree_to_list(root1))
print_binary_tree_visually(root1)

print(binary_tree_to_list(root1))
print_binary_tree_visually(root2)

print(isSameTree_BFS(None, root1, root2))
print(isSameTree_DFS(None, root1, root2))