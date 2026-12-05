import sys


def get_puzzle_input(file_name: str) -> list[list[str]]:
    """Read the file and return the maps"""
    maps = []
    current = []
    with open(file_name) as file:
        for line in file:
            line = line.strip()
            if line:
                current.append(line)
            elif current:          # blank line ends a map (ignores extra blank lines)
                maps.append(current)
                current = []
    if current:
        maps.append(current)
    return maps


def find_squares(row: int, col: int, forest: list[str]) -> list[list[tuple[int, int]]]:
    """Return every square whose top-left corner is (row, col)."""
    rows, cols = len(forest), len(forest[0])
    squares = []

    # largest side that still fits inside the grid
    max_side = min(rows - row - 1, cols - col - 1)

    for s in range(1, max_side + 1):
        if (
            forest[row][col + s] == "#"
            and forest[row + s][col] == "#"
            and forest[row + s][col + s] == "#"
        ):
            squares.append([
                (row, col), (row, col + s),
                (row + s, col), (row + s, col + s),
            ])
    return squares


def find_rotated_squares(row: int, col: int, forest: list[str]) -> list[list[tuple[int, int]]]:
    """Return every tilted square whose topmost corner is (row, col)."""
    rows, cols = len(forest), len(forest[0])
    squares = []

    for a in range(1, rows - row):
        for b in range(1, rows - row - a):  # keeps bottom corner row <= rows-1
            right = (row + a, col + b)
            left = (row + b, col - a)
            bottom = (row + a + b, col + b - a)

            # bounds checks (also prevents negative-index wraparound)
            if not (0 <= left[1] and right[1] < cols and 0 <= bottom[1] < cols):
                continue

            if (
                forest[right[0]][right[1]] == "#"
                and forest[left[0]][left[1]] == "#"
                and forest[bottom[0]][bottom[1]] == "#"
            ):
                squares.append([(row, col), right, bottom, left])
    return squares


def main() -> list[list[tuple[int, int]]]:
    """Main runner"""
    file_name = sys.argv[1]
    maps = get_puzzle_input(file_name)
    squares = []

    for forest in maps:
        print(forest)
        for r, line in enumerate(forest):
            for c, cell in enumerate(line):
                if cell == "#":
                    squares.extend(find_squares(r, c, forest))
                    squares.extend(find_rotated_squares(r, c, forest))
        print(len(squares))
    print("Total No. of squares", len(squares))

if __name__ == "__main__":
    main()