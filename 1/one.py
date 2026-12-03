from collections import Counter
from pathlib import Path

class Solution:

    def dustyShed(self, arr: list[int]) -> int:

        # bucket sort, dont need it tho cuz ima create lots of unnecessary empty buckets most of the time

        freqs = Counter(arr)

        items = []

        for item, freq in freqs.items():
            items.append((item, freq))

        items.sort(key=lambda x: x[1], reverse=True)  # take out reverse for part 2

        return items[0][0] * items[1][0] * items[2][0]

file_path = Path(__file__).with_name("test.txt")

with open(file_path) as f:
    lines = f.read().strip().splitlines()

test = []

for line in lines:
    test.append(line)

test = [ int(num) for num in test ]

print(Solution().dustyShed(test))