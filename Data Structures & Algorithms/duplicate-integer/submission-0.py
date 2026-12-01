'''
Intuition
Return True if any value appears twice. 
Comparing every pair is O(n**2).
Walk the array once and remember what you've seen in the set.
If current num already in set, we found a duplicate.
If not, record and keep going.

Key structure: seen, a set of nums encountered so far (O(1) checks).
Ordering; check before adding.

Time: O(n), one pass with O(1) set operations.
Space: O(n)
Trace below: nums = [1, 2, 3, 1]  ->  expected True
'''
class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        # Sets store unique values and use hashing
        # so 'n in seen' is O(1).
        seen = set()
        for n in nums:
            # Check to see if the value appeared earlier
            if n in seen:
                # Stop; one duplicate is enough
                return True
            # Not seen yet: record so it can be checked against later.
            seen.add(n)
        # n=1: 1 in {}?        No  -> seen = {1}
        # n=2: 2 in {1}?       No  -> seen = {1, 2}
        # n=3: 3 in {1, 2}?    No  -> seen = {1, 2, 3}
        # n=1: 1 in {1, 2, 3}? YES -> return True (exits loop and function)

        # Only reached if the loop finished with no hit: all values are unique.
        # e.g. nums = [1, 2, 3]  ->  seen = {1, 2, 3}, loop ends, return False
        return False

    # One-line alternative: return len(set(nums)) != len(nums)
    # set() drops duplicates, so a shorter set means something repeated.
    # Same O(n) time, but it always builds the full set. 
    # Loop above can stop early at the first duplicate.
