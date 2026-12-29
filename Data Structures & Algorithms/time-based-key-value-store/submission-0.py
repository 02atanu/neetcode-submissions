class TimeMap:

    def __init__(self):
        self.store = {}

    def set(self, key: str, value: str, timestamp: int) -> None:
        k = key
        if k not in self.store:
            self.store[k] = []
        self.store[k].append([value, timestamp])
        
    def get(self, key: str, timestamp: int) -> str:
        res = ""
        values = self.store.get(key, [])

        l = 0
        r = len(values) - 1

        while l <= r:
            m = l + (r - l)//2

            if values[m][1] <= timestamp:
                res = values[m][0]
                l = m + 1
            else:
                r = m -1
        return res


