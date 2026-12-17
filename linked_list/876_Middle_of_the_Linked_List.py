'''
Given the head of a singly linked list, return the middle node of the linked list.

If there are two middle nodes, return the second middle node.
 

Example 1:
Input: head = [1,2,3,4,5]
Output: [3,4,5]
Explanation: The middle node of the list is node 3.

Example 2:
Input: head = [1,2,3,4,5,6]
Output: [4,5,6]
Explanation: Since the list has two middle nodes with values 3 and 4, we return the second one.
 

Constraints:

The number of nodes in the list is in the range [1, 100].
1 <= Node.val <= 100
'''
'''
Approach
Fast and slow pointter
start at head
while fast and fast.net is not None
    move slow -> slow.next
    move fast -> fast.next.next
slow will be the middle of list
'''
from helper_modules.ListNode import ListNode
from helper_modules.Helper_Linked_List import array_to_linked_list, print_linked_list

class Solution:
    def middleNode(self, head: ListNode | None) -> ListNode | None:
        if not head:
            return None

        fast = head
        slow = head

        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

        result = list()
        while slow:
            result.append(slow.val)
            slow = slow.next

        return result

nums= [1,2,3,4,5,6]
root = array_to_linked_list(nums)
print_linked_list(root)

sol = Solution()
print(sol.middleNode(root))