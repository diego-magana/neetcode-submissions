'''
Intuition
Cars can't pass each other. 
A faster car that catches a slower car ahead of it joinng it 
and moves at the slower car's speed, forming a fleet.
Question: does a car reach the one ahead before the target?

Compare ARRIVAL times, not speed: time = (target - position) / speed.
Process cars from closest to target to farthest:
If a car would arrive at the same time or earlier (<=) then the fleet
directly ahead, it catches up before or at the target and merges.
It's absorbed, fleet keep the slower (or larger) time ahead of it.
If it would arrive later, it never catches up and forms new fleet.

Stack = the arrival time of each fleet, nearest to target at the bottom.
The top is always the fleet directly ahead of the current car.

Time: O(nlogn) for the sort     Space: O(n)
Trace below: target = 12, position = [10, 8, 0, 5, 3], speed = [2, 4, 1, 1, 3]  ->  3
'''
class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        # zip pairs the two lists element by element: (10,2), (8,4), (0,1), ...
        # so each car's position and speed stay together through the sort.
        pair = [(p, s) for p, s in zip(position, speed)]
        # Tuples sort by their first value, so this sorts by position.
        # reverse=True -> closest to target first.
        pair.sort(reverse=True)
        # pair = [(10,2), (8,4), (5,1), (3,3), (0,1)]

        stack = []  # arrival time of each fleet
        for p, s in pair:
            stack.append((target - p) / s)  # this car's solo arrival time.
            # Compare with the fleet directly ahead (the previous top).
            # <= : arriving a tthe same time or earlier means it caught up,
            # so pop the car's time and keep the fleet ahead's slower time.
            # len(stack) >= 2 guards stack[-2] when there's only one entry.
            if len(stack) >= 2 and stack[-1] <= stack[-2]:
                stack.pop()
        # (10,2): (12-10)/2 = 1.0                      -> [1.0]
        # (8,4):  (12-8)/4  = 1.0, 1.0 <= 1.0 merge    -> [1.0]
        # (5,1):  (12-5)/1  = 7.0, 7.0 <= 1.0? no      -> [1.0, 7.0]
        # (3,3):  (12-3)/3  = 3.0, 3.0 <= 7.0 merge    -> [1.0, 7.0]
        # (0,1):  (12-0)/1  = 12.0, 12.0 <= 7.0? no    -> [1.0, 7.0, 12.0]

        # Each remaining entry is one fleet.
        return len(stack)
        # -> 3