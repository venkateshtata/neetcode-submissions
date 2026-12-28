from collections import deque

class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:

        unlocks = [[] for i in range(numCourses)]
        needs = [0] * numCourses

        for a, b in prerequisites:
            unlocks[b].append(a)
            needs[a]+=1

        ready = deque()

        for c in range(numCourses):
            if needs[c]==0:
                ready.append(c)

        order = []

        while ready:
            course = ready.popleft()
            order.append(course)
            arr = unlocks[course]

            for c in arr:
                needs[c]-=1
                if needs[c]==0:
                    ready.append(c)

        return order if len(order) == numCourses else []

        



        