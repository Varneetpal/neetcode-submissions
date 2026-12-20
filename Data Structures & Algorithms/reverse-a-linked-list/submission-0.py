# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:

        curr = head
        values = []

        while curr:
            values.append(curr.val)
            curr = curr.next

        values.reverse()
        i = 0

        curr = head
        while curr:
            curr.val = values[i]
            curr = curr.next
            i += 1

        return head
            


        