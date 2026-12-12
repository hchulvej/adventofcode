with open("2026_02.txt") as f:
    steps = f.read().strip()

# https://www.youtube.com/watch?v=bi8JNNxr140

## Part 1
part1 = 0
current = 0
for ch in steps:
    idx = 'roygbv'.index(ch)
    diff = idx - current
    if diff < 1:
        diff += 6
    part1 += diff
    current = idx

print(f'Part 1: {part1}')

## Part 2
part2 = len(steps) * 6 - 5

print(f'Part 2: {part2}')