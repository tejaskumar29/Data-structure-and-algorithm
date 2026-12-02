class TimeMap:
    def __init__(self):
        self.times = defaultdict(list)   # key -> [timestamps]
        self.values = defaultdict(list)  # key -> [values], parallel to times

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.times[key].append(timestamp)
        self.values[key].append(value)

    def get(self, key: str, timestamp: int) -> str:
        if key not in self.times:
            return ""
        i = bisect_right(self.times[key], timestamp)  # first index with ts > timestamp
        return self.values[key][i - 1] if i else ""