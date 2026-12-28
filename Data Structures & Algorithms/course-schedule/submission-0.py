from collections import deque

class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        unlocks = [[] for i in range(numCourses)]
        needs = [0] * numCourses

        for a, b in prerequisites:
            unlocks[b].append(a)
            needs[a]+=1

        ready = deque()

        for i in range(numCourses):
            if needs[i] == 0:
                ready.append(i)

        total_visits = 0
        
        while ready:
            course = ready.popleft()
            total_visits+=1
            arr = unlocks[course]

            for c in arr:
                needs[c]-=1
                if needs[c] == 0:
                    ready.append(c)

        return total_visits == numCourses







        