# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        slow = fast = head

        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        
        first_half = head
        second_half = self.reverseList(slow.next)
        slow.next = None

        while first_half and second_half:
            next1, next2 = first_half.next, second_half.next
            first_half.next = second_half
            second_half.next = next1

            first_half = next1
            second_half = next2
        

    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        prev = None
        while head:
            next = head.next
            head.next = prev
            prev = head
            head = next
        
        return prev

        