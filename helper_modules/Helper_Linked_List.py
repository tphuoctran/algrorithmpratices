from helper_modules.ListNode import ListNode

def array_to_linked_list(arr: list[int]) -> Optional[ListNode]:
    dummy = ListNode()
    current = dummy
    
    for num in arr:
        current.next = ListNode(num)
        current = current.next
        
    return dummy.next

def print_linked_list(head: Optional[ListNode]) -> None:
    values = []
    while head:
        values.append(str(head.val))
        head = head.next
    print(" -> ".join(values) if values else "Empty")