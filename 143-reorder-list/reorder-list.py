# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reorderList(self, head: ListNode | None) -> None:
        if not head or not head.next:
            return
        first=head
        last=head
        while last and last.next:
            first=first.next
            last=last.next.next
        prev=None
        curr=first.next
        first.next=None
        while curr:
            temp=curr.next
            curr.next=prev
            prev=curr
            curr=temp
        slow=head
        fast=prev
        while fast:
            temp1=slow.next
            temp2=fast.next
            slow.next=fast
            fast.next=temp1
            slow,fast=temp1,temp2
