"""
Problem:
given a list of weights of people and the weight limit for the boats, determine
the # of boats needed to carry all people
A boat can have at most 2 people

Notes:
- we can be greedy and always want to pair the heaviest person with lightest person
- so we sort the array and then do two pointers

Time complexity: O(nlgn) where n is the size of people
Auxiliary space: O(n) where n is the size of people
"""

class Solution:
    def numRescueBoats(self, people: list[int], limit: int) -> int:
        
        people.sort()

        i = 0
        j = len(people) - 1
        boats = 0
        while i <= j:

            if people[i] + people[j] <= limit:
                i += 1
                j -= 1
            else:
                j -= 1
            
            boats += 1
        
        return boats