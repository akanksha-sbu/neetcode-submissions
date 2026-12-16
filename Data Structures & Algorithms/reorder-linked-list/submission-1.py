# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        mid = self.findMid(head)
        if not mid.next:
            return
        head2 = mid.next
        mid.next = None
        head2 = self.reverse(head2)
        print(head2.val)
        self.interleave(head, head2)
    
    def interleave(self, head1: Optional[ListNode], head2: Optional[ListNode]) -> None:
        
        while head1 and head2:
            next1 , next2 = head1.next, head2.next
            head1.next = head2
            head2.next = next1

            head1 = next1
            head2 = next2
    
    def reverse(self, head: Optional[ListNode]) -> ListNode:
        last = None
        curr = head

        while curr:
            next_node = curr.next
            curr.next = last
            last = curr
            curr = next_node
        
        return last

    def findMid(self, head: Optional[ListNode]) -> ListNode:
        fast = slow = head

        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        
        return slow
