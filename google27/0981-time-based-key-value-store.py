"""
Problem:
we need to implement a key value store but each value with have a timestamp associated with it
so when we set(), we add the key value pair to the store at that timestamp
when we get, we want to retrieve the value associated with the key and timestamp
if it doesn't exist, then we want to get the value with largest timestamp that's less than 
"timestamp"
if even that doesn't exist or key doesn't exist then return ""
when we call set(), timestamps are strictly increasing

Notes:
- we can just use a hashmap for the key value store
- for each key, we will have an array to hold pairs of (timestamp, value)
- notice that since timestamps are strictly increasing, we can perform binary search on it
  when we are doing get
- after the while loop, notice how l is the smallest value greater than our target
  and r is the largest value smaller than our target
- we want to return r, since we need smaller timestamp

Time complexity:
- set: O(1)
- get: O(lgn) where n is the # of values associated with the key

Auxiliary space:
- set: O(1)
- get: O(1)
"""

class TimeMap:

    def __init__(self):
        self.m = {}

    def set(self, key: str, value: str, timestamp: int) -> None:
        
        if key not in self.m:
            self.m[key] = [(timestamp, value)]
        else:
            self.m[key].append((timestamp, value))

    def get(self, key: str, timestamp: int) -> str:
        
        if key not in self.m or self.m[key][0][0] > timestamp:
            return ""

        l = 0
        r = len(self.m[key]) - 1

        while l <= r:

            mid = (l + r) // 2

            if timestamp > self.m[key][mid][0]:
                l = mid + 1
            elif timestamp < self.m[key][mid][0]:
                r = mid - 1
            else:
                return self.m[key][mid][1]
        
        return self.m[key][r][1]
        


# Your TimeMap object will be instantiated and called as such:
# obj = TimeMap()
# obj.set(key,value,timestamp)
# param_2 = obj.get(key,timestamp)