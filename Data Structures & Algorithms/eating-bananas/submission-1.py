class Solution:
    def feasible(self, piles, k, h): # O(n)
        if k<=0:
            return False
        piles = piles.copy()

        total = len(piles)
        ban = 0
        counterHour = 0
        while ban < total:
            if piles[ban] != 0:
                if k < piles[ban]:
                    piles[ban] -= k
                else:
                    piles[ban] = 0
                    ban += 1
            else:
                ban += 1

            counterHour += 1

        if counterHour <= h:
            return True
        return False
                


    def minEatingSpeed(self, piles: List[int], h: int) -> int:

        left = 1
        right = max(piles)
        lastFeas = right

        while left <= right:
            mid = (left+right)//2
            
            if self.feasible(piles, mid, h):
                lastFeas = mid
                right = mid - 1

            else:
                left = mid+1
        return lastFeas