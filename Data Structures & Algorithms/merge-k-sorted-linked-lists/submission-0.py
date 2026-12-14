
import heapq
from itertools import count

class Solution:
    def mergeKLists(self, lists):

        # Create an empty Min Heap
        heap = []

        # Create a counter for unique numbers
        counter = count()

        # Insert the first node of every linked list
        for node in lists:
            if node:
                heapq.heappush(
                    heap,
                    (node.val, next(counter), node)
                )

        # Create a dummy node
        dummy = ListNode(0)

        # Current points to the last node
        current = dummy

        # Continue until the heap becomes empty
        while heap:

            # Remove the smallest node
            value, _, node = heapq.heappop(heap)

            # Attach it to the merged linked list
            current.next = node

            # Move current forward
            current = current.next

            # Insert the next node of the same list
            if node.next:
                heapq.heappush(
                    heap,
                    (node.next.val, next(counter), node.next)
                )

        # End the merged linked list
        current.next = None

        # Return the actual head, skipping dummy
        return dummy.next

        