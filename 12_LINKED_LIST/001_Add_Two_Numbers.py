# Problem: Add Two Numbers
#
# You are given two non-empty linked lists representing two non-negative integers.
#
# The digits are stored in reverse order, and each node contains a single digit.
#
# Add the two numbers and return the sum as a linked list.
#
# Example 1:
# Input:
# l1 = [2,4,3]
# l2 = [5,6,4]
#
# Output:
# [7,0,8]
#
# Explanation:
# 342 + 465 = 807
#
# Example 2:
# Input:
# l1 = [0]
# l2 = [0]
#
# Output:
# [0]
#
# Example 3:
# Input:
# l1 = [9,9,9,9,9,9,9]
# l2 = [9,9,9,9]
#
# Output:
# [8,9,9,9,0,0,0,1]

class ListNode(object):
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
class Solution(object):
    def addTwoNumbers(self, l1, l2):
        dummy = ListNode(0)
        current = dummy
        carry = 0
        while l1 != None or l2 != None or carry != 0:
            num1 = 0
            num2 = 0
            if l1 != None:
                num1 = l1.val

            if l2 != None:
                num2 = l2.val
                total = num1 + num2 + carry
                carry = total // 10

            newNode = ListNode(total % 10)
            current.next = newNode
            current = current.next
            if l1 != None:
                l1 = l1.next
            if l2 != None:
                l2 = l2.next

            return dummy.next