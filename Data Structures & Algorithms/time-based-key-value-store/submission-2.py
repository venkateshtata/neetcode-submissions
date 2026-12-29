class TimeMap:

    def __init__(self):
        self.diary = {}

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key not in self.diary:
            self.diary[key] = []

        self.diary[key].append((timestamp, value))


    def get(self, key: str, timestamp: int) -> str:
        if key not in self.diary:
            return ""

        entries = self.diary[key]
        best = ""
        left, right = 0, len(entries)-1

        while left <= right:
            mid = (left + right) // 2

            if entries[mid][0] <= timestamp:
                best = entries[mid][1]
                left = mid + 1
            else:
                right = mid - 1 

        return best

        
