from pathlib import Path
from collections import Counter

class Solution:

    def fulminatingFarmland(self, program: str) -> int:

        """
        order is: r o y g b v 

        we can do like a map? we can give these all a number from 1-6 or 0-5 so we start off knowing the dist

        so then we can tell how far they are from completing this cycle, and how far the next piece is from the start of a cycle
        """

        hashmap = {
            "r": 0,
            "o": 1,
            "y": 2,
            "g": 3,
            "b": 4,
            "v": 5
        }

        """
        also note that we start on 0 (red).

        we must rearrange the elements in the input program to maximize distance now
        """

        """
        since we start at red, theres forced to be an algorithm / pattern that works for all.

        we want:
        - reds first, to get dist 6
        - violet next, to get dist 5
        - blue next, to get dist 5
        - green next, to get dist 5
        - yellow next, to get dist 5
        - orange next, to get dist 5

        lets rearrange the inputs:
        """

        # PART TWO ONLY
        # freqs = Counter(program)

        # max_program = ""

        # for waypoint in ("r", "v", "b", "g", "y", "o"):
        #     max_program += waypoint * freqs[waypoint]

        total = 0
        curr_waypoint = "r"

        for waypoint in max_program:
            if hashmap[waypoint] > hashmap[curr_waypoint]:
                total += hashmap[waypoint] - hashmap[curr_waypoint]
            else:
                total += (6 - hashmap[curr_waypoint]) + hashmap[waypoint]

            curr_waypoint = waypoint

        return total

test = ""

file_path = Path(__file__).with_name("test.txt")
with open(file_path) as f:
    test = f.read().strip()

print(Solution().fulminatingFarmland(test))