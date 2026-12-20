from collections import Counter

class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:

        k = len(s1)
        need = Counter(s1)
        window = Counter(s2[:k])

        if need == window:
            return True

        for r in range(k, len(s2)):
            new = s2[r]
            old = s2[r - k]

            window[new] += 1
            window[old] -= 1

            if window[old] == 0:
                del window[old]

            if need == window:
                return True

        return False




        