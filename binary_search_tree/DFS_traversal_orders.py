'''
In a Binary Search Tree (BST), inorder, preorder, and postorder are depth-first traversals named after when you visit the root relative to its left and right subtrees:

Inorder (Left → Root → Right): Visits nodes in sorted (ascending) order on a valid BST.

• Preorder (Root → Left → Right): Visits the root first. Useful for copying/cloning a tree or serializing it so inserting values in that order rebuilds the same BST shape.

• Postorder (Left → Right → Root): Visits children before the root. Useful for deleting/freeing a tree from leaves up or evaluating bottom-up expressions.

Suppose a BST has root 10, left child 5 (with left 2, right 7), and right child 15:
• Inorder: 2, 5, 7, 10, 15
• Preorder: 10, 5, 2, 7, 15
• Postorder: 2, 7, 5, 15, 10

Python Implementation

def inorder(node):
  if not node:
    return []
  return inorder(node.left) + [node.val] + inorder(node.right)


def preorder(node):
  if not node:
    return []
  return [node.val] + preorder(node.left) + preorder(node.right)


def postorder(node):
  if not node:
    return []
  return postorder(node.left) + postorder(node.right) + [node.val]
'''

'''

1. Preorder (Root → Left → Right)

Push the root onto the stack, then pop and record values. Push the right child before the left child so the left child is popped and processed first (LIFO).
python
def preorder(root):
  if not root:
    return []

  stack = [root]
  res = []

  while stack:
    node = stack.pop()
    res.append(node.val)

    # Push right first so left is popped first
    if node.right:
      stack.append(node.right)
    if node.left:
      stack.append(node.left)

  return res
Use code with caution.

2. Inorder (Left → Root → Right)

Use a pointer (curr) to walk as far left as possible, pushing nodes onto the stack along the way. When you hit None, pop from the stack, record the value, and step right.
python
def inorder(root):
  stack = []
  res = []
  curr = root

  while curr or stack:
    # Go as far left as possible
    while curr:
      stack.append(curr)
      curr = curr.left

    # Process the node, then move to its right subtree
    curr = stack.pop()
    res.append(curr.val)
    curr = curr.right

  return res
Use code with caution.

3. Postorder (Left → Right → Root)

The cleanest stack approach modifies preorder (Root → Right → Left) and reverses the result at the end (res[::-1]).
python
def postorder(root):
  if not root:
    return []

  stack = [root]
  res = []

  while stack:
    node = stack.pop()
    res.append(node.val)

    # Push left first so right is popped first (Root -> Right -> Left)
    if node.left:
      stack.append(node.left)
    if node.right:
      stack.append(node.right)

  # Reverse to get Left -> Right -> Root
  return res[::-1]
'''