'''
Intuition
A consecutive sequence is a run like 1, 2, 3, 4.
Sorting would find the runs in O(nlogn).
For O(n), put ever number in a set for O(1) lookups,
then measure each run once starting from its first number:
- num is the start of a run exactly when num - 1 is not in the set.
- from a start, count upward (num+1, num+2,...) while they exist. 
Numbers in the middle of the run are skipped,
so no run is counted twice. 

Key structure: numSet, a set of all numbers,
giving O(1) "does x exist?" checks.

Time: O(n). The nested while looks like O(n**2) but each number
is walked over at most once in total, b/c only starts begin a walk.
Space: O(n) for the set.
Trace below: 
nums = [100, 4, 200, 1, 3, 2]  ->  expected 4  (1, 2, 3, 4)
'''
class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        # set(nums) removes duplicates and gives 
        # O(1) membership checks with 'in'.
        # Checking with 'x in list' would be O(n) each time,
        # making the whole thing O(n**2).
        numSet = set(nums)
        # numSet = {1, 2, 3, 4, 100, 200}
        longest = 0 # best run length found so far (0 if nums empty)
        
        # Iterate over numSet, not nums: duplicates are gone, 
        # a run's start can't trigger the same walk more than once.
        for num in numSet:
            # Start check, if num - 1 exists, num is mid-run -> skip.
            # Its run will be counted from its true start.
            if (num - 1) not in numSet:
                length = 1  # the run so far: just num itself
                # Walk upward: num + length is the next number
                # the consecutive sequence requires.
                # length = 1 -> check num + 1, length = 2 -> num + 1, ...
                while (num + length) in numSet:
                    length += 1
                # The run ended: keep the best. 
                longest = max(length, longest)

        # num=100: 99 not in set  -> start. 101 missing -> length=1, longest=1
        # num=4:   3 in set       -> mid-run, skip
        # num=200: 199 not in set -> start. 201 missing -> length=1, longest=1
        # num=1:   0 not in set   -> start. 2 in -> length=2
        #                                   3 in -> length=3
        #                                   4 in -> length=4
        #                                   5 missing -> longest=4
        # num=3:   2 in set -> skip
        # num=2:   1 in set -> skip
        # Lookups: 1, 2, 3, 4 were each walked once (inside 1's run), 
        # which is why the total work is O(n) and not O(n^2). 
        return longest
        # -> 4