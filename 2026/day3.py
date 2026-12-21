#!/usr/bin/python


from helpers.day3_grids import EXAMPLES, EXAMPLES_PART2


def main():
	grid = get_input('inputs/input_day3.txt')
	num_squares = part1(grid)
	print(f"Part 1: {num_squares}")
	num_squares = part2(grid)
	print(f"Part 2: {num_squares}")
	return


def test():
    for i, (grid, expected) in enumerate(EXAMPLES):
        got = part1(grid)
        assert got == expected, (
            f"Part 1 example {i}: expected {expected}, got {got}\n"
            + "\n".join(grid))
    for i, (grid, expected) in enumerate(EXAMPLES_PART2):
        got = part2(grid)
        assert got == expected, (
            f"Part 2 example {i}: expected {expected}, got {got}\n"
            + "\n".join(grid))


def part1(grid):
	num_squares = 0
	for r, row in enumerate(grid):
		for c, col in enumerate(row):
			x = grid[r][c]
			if x != '#':
				continue
			largest_size = min(len(grid)-r, len(row)-c)
			for size in range(1, largest_size):
				if check_square(grid, (r,c), size, 0):
					num_squares += 1
	return num_squares


def part2(grid):
	num_squares = 0
	for r, row in enumerate(grid):
		for c, col in enumerate(row):
			x = grid[r][c]
			if x != '#':
				continue
			for size in range(1, len(grid)-r):
				for offset in range(size):
					if check_square(grid, (r,c), size, offset):
						num_squares += 1
	return num_squares


def check_square(grid, anchor, size, offset=0):
	row, col= anchor
	a = offset
	b = size - offset
	# check for negative indices
	if a > (col+b) or a > col:
		return False
	try:
		# top-right corner
		if grid[row+a][col+b] != '#':
			return False
		# bottom-right corner
		if grid[row+a+b][col+b-a] != '#':
			return False
		# bottom-left corner
		if grid[row+b][col-a] != '#':
			return False
		return True
	except IndexError as err:
		return False


def get_input(path):
	with open(path, 'r') as file:
		data = [line.strip() for line in file.readlines()]
	return data


if __name__ == '__main__':
	test()
	main()