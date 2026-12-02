class Solution:
    def insertionSortList(self, head: ListNode | None) -> ListNode | None:

        dummy = ListNode(-6000)

        
        dummy.next = head
        head = head.next
        dummy.next.next = None
        tail = dummy.next                   

        while head:
            insert = dummy
            while insert:
                if tail.val <= head.val:    
                    tail.next = head       
                    head = head.next
                    tail = tail.next        
                    tail.next = None
                    break
                elif insert.next.val >= head.val:   
                    temp = head.next
                    head.next = insert.next
                    insert.next = head
                    head = temp
                    break              
                insert = insert.next

        return dummy.next