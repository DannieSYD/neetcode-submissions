# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        # 2 4 6 8 10
        # 10 8 6 4 2
        # 2 10 4 8 6
        # link1[i].next = link2[i]
        # link2[i].next = link1[i]
        # even: i in range(len(list) / 2 - 1)
        # odd: i in range(len(list) // 2)

        slow = fast = head
        while fast.next and fast.next.next:
            slow = slow.next
            fast = fast.next.next
        
        curr = slow.next
        slow.next = None
        prev = None

        while curr:
            next_node = curr.next
            curr.next = prev
            prev = curr
            curr = next_node
        
        first, second = head, prev
        while second:
            t_1 = first.next
            t_2 = second.next

            first.next = second
            second.next = t_1

            first = t_1
            second = t_2