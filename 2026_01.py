import heapq

with open("2026_01.txt") as f:
    lines = f.read().splitlines()
    lines.sort()

## Part 1
count = {a: 0 for a in range(100, 1000)}

for line in lines:
    count[int(line[0:3])] += 1

for i in range(100, 1000):
    if count[i] == 0:
        del count[i]

top_3 = heapq.nlargest(3, count.items(), key=lambda item: item[1])

result = 1
for i in top_3:
    result *= i[0]


print("Day 1, Part 1:", result)

## Part 2
bot_3 = heapq.nsmallest(3, count.items(), key=lambda item: item[1])

result2 = 1

for i in bot_3:
    result2 *= i[0]

print("Day 1, Part 2:", result2)