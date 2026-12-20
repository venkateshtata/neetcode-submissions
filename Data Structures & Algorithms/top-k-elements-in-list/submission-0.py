class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        count_d = {}

        for n in nums:
            count_d[n] = count_d.get(n, 0) + 1

        sorted_nums = sorted(count_d, key=count_d.get, reverse=True)
        return sorted_nums[:k]

         
        