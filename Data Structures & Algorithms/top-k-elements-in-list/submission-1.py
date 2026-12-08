import heapq
from collections import Counter

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freqC = Counter(nums) #O(n)
        heap = []

        
        for num, freq in freqC.items():  # O(n)
            if len(heap) < k:
                heapq.heappush(heap, (freq, num)) #O(log n)
            else:
                heapq.heappushpop(heap, (freq, num)) #O(log n)

            
        return [item[1] for item in heap]
