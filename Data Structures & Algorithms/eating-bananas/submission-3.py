import math
class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:

        left = 1
        right = max(piles)
        curr_k = right

        while left <= right: # O(log m)
            mid = (left+right)//2
            hours = 0

            for p in piles:
                hours += math.ceil(p / mid)
            
            if hours <= h:
                curr_k = mid
                right = mid - 1

            else:
                left = mid+1
        return curr_k