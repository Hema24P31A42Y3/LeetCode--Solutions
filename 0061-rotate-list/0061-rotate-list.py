class Solution:
    def rotateRight(self, head, k):
        if not head or not head.next or k == 0:
            return head
        
        # 1. Find length and tail
        n = 1
        tail = head
        while tail.next:
            tail = tail.next
            n += 1
        
        # 2. Effective k
        k = k % n
        if k == 0:
            return head
        
        # 3. Make circle
        tail.next = head
        
        # 4. Find new tail: (n - k - 1) steps from head
        new_tail = head
        for _ in range(n - k - 1):
            new_tail = new_tail.next
        
        new_head = new_tail.next
        new_tail.next = None
        
        return new_head