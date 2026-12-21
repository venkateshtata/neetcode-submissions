from collections import deque
class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        dq = deque()
        result = []

        for i, num in enumerate(nums):

            leaving = i - k 

            if dq and dq[0] == leaving:
                dq.popleft()

            while dq:
                back = nums[dq[-1]]

                if back > num:
                    break
                else:
                    dq.pop()
            
            dq.append(i)

            if i >= k - 1:
                result.append(nums[dq[0]])
        return result















        
        # result = []
        
        # for i in range(len(nums) - k + 1):
        #     result.append(max(nums[i:i+k]))

        # return result

