class Node:
    def __init__(self,data):
        self.data = data
        self.next = next
class solution:
    def isPalindrome(self,head):

        fast = head
        slow = head

        while fast and fast.next is not None:
            slow = slow.next
            fast = fast.next.next

        if fast is not None:
            second_half = slow.next
        else:
            second_half = 

        prev = None
        current = second_half

        while current is not None:
            next_node = current.next
            current.next = prev
            prev = current
            current = next_node

        head = left
        right = prev

        while right:
            if Left.data != right.data:
                return false
            left = left.next
            right = right.next

        return true

        