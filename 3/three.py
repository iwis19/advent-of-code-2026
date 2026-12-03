from pathlib import Path
from collections import defaultdict

class Solution:

    def foggyForrest(self, map: list[list[str]]) -> int:

        rows ,cols = len(map), len(map[0])

        trees = set()
        diag = defaultdict(list)

        for r in range(rows):
            for c in range(cols):
                if map[r][c] == "#":
                    diag[r-c].append((r,c))
                    trees.add((r,c))

        """
        we can just keep on traveling by the #s again from the map, and
        if we maintain the idea of only travelling right down, then we wont
        double count anything i believe

        if its that way, then y = -x and we have a formula for whatever lies on the
        diagonal line the same.

        0 1 2
    0   . . . 
    1   . . .
    2   . . . 
        """

        counter = 0

        for r in range(rows):
            for c in range(cols):
                if map[r][c] == "#":

                    for r0, c0 in diag[r-c]:
                        if (r0 > r and c0 > c) and (r0, c) in trees and (r, c0) in trees:
                            counter += 1
                            #print(f"{r, c} and {r, c0} and {r0, c} and {r0, c0}")

        return counter

    def foggyForrest2(self, map):

        rows ,cols = len(map), len(map[0])
        
        trees = set()

        for r in range(rows):
            for c in range(cols):
                if map[r][c] == "#":
                    trees.add((r,c))

        counter = 0

        # cool geometry

        for (r1, c1) in trees:
            for (r2,c2) in trees:
                if r1 == r2 and c1 == c2:
                    continue

                dr = r2 - r1
                dc = c2 - c1

                p3 = (r1+dc, c1-dr)
                p4 = (r2+dc, c2-dr)

                if p3 in trees and p4 in trees:
                    counter += 1

        return counter // 4


file_path = Path(__file__).with_name("test.txt")

map = []

with open(file_path) as f:
    lines = f.read().strip().splitlines()
    map = [ line for line in lines ]

print(Solution().foggyForrest2(map))
