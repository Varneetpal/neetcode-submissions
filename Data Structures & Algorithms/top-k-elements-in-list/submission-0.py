from collections import defaultdict

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        dictFreq = defaultdict(int) # O(n) space

        for num in nums: # O(n) time
            dictFreq[num] += 1
        
        sorted_scores = sorted(dictFreq.items(), key=lambda x:x[1], reverse = True) # O(nlogn) time

        return [item[0] for item in sorted_scores[:k]]