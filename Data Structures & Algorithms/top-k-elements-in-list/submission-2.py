import heapq
from collections import Counter

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freqC = Counter(nums)
        bucket = [0] * (len(nums)+1)

        for num, freq in freqC.items():
            if bucket[freq] == 0:
                bucket[freq] = [num]
            else:
                bucket[freq].append(num)

        retVal = []

        for i in range(len(nums), -1, -1):
            if len(retVal) >= k:
                break
            if bucket[i] != 0:
                retVal.extend(bucket[i])

        return retVal
