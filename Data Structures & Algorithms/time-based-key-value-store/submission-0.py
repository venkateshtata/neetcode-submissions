class TimeMap:

    def __init__(self):
        self.store = {}
        

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key not in self.store:
            self.store[key] = []
        self.store[key].append((timestamp, value))
        

    def get(self, key: str, timestamp: int) -> str:
        entries = self.store.get(key, [])

        left, right = 0, len(entries) - 1

        answer = ""

        while left <= right:
            mid = (left + right) // 2

            mid_time, mid_value = entries[mid]

            if mid_time <=timestamp:
                answer = mid_value
                left = mid + 1
            else:
                right = mid - 1

        return answer