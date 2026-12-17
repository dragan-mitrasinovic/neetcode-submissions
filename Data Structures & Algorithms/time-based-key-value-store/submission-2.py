class TimeMap:

    def __init__(self):
        self.store = defaultdict(list) # ascending list of (timestamp, value)

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.store[key].append((timestamp, value))

    def get(self, key: str, timestamp: int) -> str:
        left, right = 0, len(self.store[key]) - 1
        best_guess = ""

        while left <= right:
            mid = (left + right) // 2
            mid_timestamp, mid_value = self.store[key][mid]

            if mid_timestamp == timestamp:
                return mid_value
            elif mid_timestamp < timestamp:
                best_guess = mid_value
                left = mid + 1
            else:
                right = mid - 1
        
        return best_guess
