"""
Problem:
- we have a hashmap where we can associate values and timestamps to a key
E.g. foo -> "hi" with timestamp 1
         -> "bye" with timestamp 2
- implement a class where you can set keys and also retrieve keys based off timestamp
- if we're trying to retrieve a key where the timestamp is not present, then we return the previous
  timestamp
- if a previous timestamp doesn't exist then return ""
- set() will be called with strictly increasing timestamps

Notes:
- we have a hashmap where the value is an array of tuples
    - the tuples will represent (timestamp, value)
- since we're adding values with timestamps of strictly increasing order
  our array will always be sorted
- so when we do get, we can perform binary search

Time complexity:
- set(): O(1)
- get(): O(lgn) where n is the size of the value associated to the key

Auxiliary space:
- set(): O(1)
- get(): O(1)
"""

class TimeMap:

    def __init__(self):
        
        self.m = {}

    def set(self, key: str, value: str, timestamp: int) -> None:
        
        if self.m.get(key):
            self.m[key].append((timestamp, value))
        else:
            self.m[key] = [(timestamp, value)]

    def get(self, key: str, timestamp: int) -> str:
        
        if not self.m.get(key) or self.m[key][0][0] > timestamp:
            return ""

        arr = self.m[key]
        l = 0
        r = len(arr) - 1

        while l <= r:

            m = (l + r) // 2

            if arr[m][0] < timestamp:
                l = m + 1
            elif arr[m][0] > timestamp:
                r = m - 1
            else:
                return arr[m][1]

        return arr[r][1]
        


# Your TimeMap object will be instantiated and called as such:
# obj = TimeMap()
# obj.set(key,value,timestamp)
# param_2 = obj.get(key,timestamp)