'''
Given the root of a binary tree, return the level order traversal of its nodes' values. (i.e., from left to right, level by level).

Example 1:
Input: root = [3,9,20,null,null,15,7]
Output: [[3],[9,20],[15,7]]

Example 2:
Input: root = [1]
Output: [[1]]

Example 3:
Input: root = []
Output: []
 

Constraints:

The number of nodes in the tree is in the range [0, 2000].
-1000 <= Node.val <= 1000
'''
'''
Intuition
    BFS
Approach
'''
from helper_modules.TreeNode import TreeNode
from helper_modules.Helper_Binary_Tree import build_binary_tree, print_binary_tree_visually, binary_tree_to_list

def levelOrder(self, root: TreeNode | None) -> list[list[int]]:
    result = list()
    if not root:
        return result

    if root.left is None and root.right is None:
        result.append([root.val])
        return result

    queue = list()
    queue.append((root, 1))

    current_level = 1
    current_level_list = list()
    
    while queue:
        node, level = queue.pop(0) 

        if current_level == level:
            current_level_list.append(node.val)
        else:
            current_level = level
            result.append(current_level_list)
            current_level_list = list()
            current_level_list.append(node.val)

        if node.left is not None:
            queue.append((node.left, level + 1))

        if node.right is not None:
            queue.append((node.right, level + 1))

    if len(current_level_list) > 0:
        result.append(current_level_list)
    return result

nums = [3,9,20,None,None,15,7]
#nums = [3]

root = build_binary_tree(nums)

print(binary_tree_to_list(root))
print_binary_tree_visually(root)

print(levelOrder(None, root))