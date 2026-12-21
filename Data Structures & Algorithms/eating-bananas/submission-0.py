import math

class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:

        def hours_needed(speed):
            total = 0
            for bananas in piles:
                total += math.ceil(bananas/speed)
            return total

        slowest = 1
        fastest = max(piles)
        best = fastest

        while slowest <= fastest:
            speed = (slowest + fastest) // 2

            if hours_needed(speed)<=h:
                best = speed
                fastest = speed - 1
            else:
                slowest = speed + 1

        return best
        