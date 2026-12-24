class MedianFinder:

    def __init__(self):
        #max_heap store the smallest half of the numbers
        #using the negative values for the max heap because python support the min heap by default
        self.maxHeap = []
        #min heap store the larger half of the numbers
        self.minHeap = []


    def addNum(self, num: int) -> None:
        #insert the new number in maxheap 
        heapq.heappush(self.maxHeap, -num)
        #remove the largest element form the maxheap
        largest = -heapq.heappop(self.maxHeap)
        #insert the number into the min heap
        heapq.heappush(self.minHeap,largest)
        #balance both heaps
        if len(self.minHeap) > len(self.maxHeap):
            #remove the smallest element form the min heap
            smallest = heapq.heappop(self.minHeap)
            #move it back to maxheap
            heapq.heappush(self.maxHeap,-smallest)
        
    def findMedian(self) -> float:
        if len(self.maxHeap)>len(self.minHeap):
            return -self.maxHeap[0]
        return (-self.maxHeap[0]+self.minHeap[0])/2
        


# Your MedianFinder object will be instantiated and called as such:
# obj = MedianFinder()
# obj.addNum(num)
# param_2 = obj.findMedian()