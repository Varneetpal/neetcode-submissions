# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        # Most optimal O(n) time and O(1) space
        curr = head
        prev = None

        while curr:
            temp = curr.next
            curr.next = prev
            prev = curr

            curr = temp

        return prev
