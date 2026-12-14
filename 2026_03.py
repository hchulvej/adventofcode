data = []

with open("2026_03_2.txt", "r") as infile:
    # Læser en linje ad ganget: ['#.#.#', '.....', ...]
    lines = [line.strip() for line in infile if line.strip()]

# Opsplitter rækkerne i lister af tegn: [['#', '.', '#', '.', '#'], ['.', '.', '.', '.', '.'], ...]
data = [list(row) for row in lines]
    
# Bemærk: vandret er første indeks, lodret er andet indeks

## Part 1

print(data[1][4])