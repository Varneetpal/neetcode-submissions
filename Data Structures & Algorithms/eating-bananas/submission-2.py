import math
class Solution:
    def feasible(self, piles, k, h): # O(n)
        if k<=0:
            return False

        piles = piles.copy()

        totalHours = 0
        for ban in piles:
            totalHours += math.ceil(ban/k)

        if totalHours <= h:
            return True
        return False
                


    def minEatingSpeed(self, piles: List[int], h: int) -> int:

        left = 0
        right = max(piles)
        curr_k = right

        while left <= right:
            mid = (left+right)//2
            
            if self.feasible(piles, mid, h):
                curr_k = mid
                right = mid - 1

            else:
                left = mid+1
        return curr_k