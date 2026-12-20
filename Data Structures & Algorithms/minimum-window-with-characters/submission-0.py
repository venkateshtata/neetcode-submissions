from collections import Counter

class Solution:
    def minWindow(self, s: str, t: str) -> str:
        need = Counter(t)
        window = Counter()
        have, required = 0, len(need)

        best_len = float("inf")
        best_l = 0
        l = 0

        for r, c in enumerate(s):
            window[c]+=1
            if c in need and window[c] == need[c]:
                have+=1

            while have == required:
                if r - l + 1 < best_len:
                    best_len = r - l + 1
                    best_l = l

                left = s[l]
                window[left] -= 1

                if left in need and window[left] < need[left]:
                    have-=1
                l+=1

        if best_len == float("inf"):
            return ""
        else:
            return s[best_l:best_l + best_len]

        