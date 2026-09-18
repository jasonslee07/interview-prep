"""
Problem:
given a list of weights, that represent the weight of a person return the least
number of boats needed to seat all the people
We are given a limit that represents the total weight each boat can carry
Only 2 people can fit on a boat
We have unlimited boats

Notes:
- we always want to put the heaviest people on the boats first, and then if there's space
  we want to fit the lightest people on
- so we should sort the array and have two pointers
- we will always be decrementing the right pointer since we're always going to put the heavy person on
- however we will only increment the left pointer if we can also fit that light person with the heavy person
- note that the extra space is linear because of the sort

Time complexity: O(nlgn) where n is the length of people
Auxiliary space: O(n) where n is the length of people
"""

class Solution:
    def numRescueBoats(self, people: list[int], limit: int) -> int:
        
        people.sort()
        res = 0
        i = 0
        j = len(people) - 1

        while i <= j:

            if people[i] + people[j] <= limit:
                i += 1
            res += 1
            j -= 1
        
        return res 