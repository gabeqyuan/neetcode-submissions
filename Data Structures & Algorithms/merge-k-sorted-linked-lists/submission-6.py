# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
    #merge two at a time until its all merged
        if not lists or len(lists) == 0:
            return None
        if len(lists) == 1:
            return lists[0] 
        while len(lists) > 1:
            mergedList = []

            for i in range(0, len(lists), 2):
                l1 = lists[i]
                l2 = lists[i + 1] if (i + 1) < len(lists) else None
                mergedList.append(self.merge2(l1, l2))
            lists = mergedList
            
        return lists[0]
    def merge2(self, l1, l2):
        dummy = ListNode()
        if l1 == None:
            return l2
        if l2 == None:
            return l1
        newList = dummy
        while l1 and l2:
            
            if l1.val >= l2.val:
                newList.next = l2
                l2 = l2.next
            else:
                newList.next = l1
                l1 = l1.next
            newList = newList.next
        if l1:
            newList.next = l1
        if l2:
            newList.next = l2
        return dummy.next