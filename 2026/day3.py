#!/usr/bin/python


from helpers.day3_grids import EXAMPLES


def main():
	grid = get_input('inputs/input_day3.txt')
	num_squares = part1(grid)
	print(f"Part 1: {num_squares}")
	return


def test():
	for grid, squares in EXAMPLES:
		assert part1(grid) == squares


def part1(grid):
	num_squares = 0
	for r, row in enumerate(grid):
		for c, col in enumerate(row):
			x = grid[r][c]
			if x != '#':
				continue
			largest_size = min(len(grid)-r, len(row)-c)
			for size in range(1, largest_size):
				if check_square(grid, (r,c), size):
					num_squares += 1
	return num_squares


def check_square(grid, coord, size):
	row, col= coord
	# top-right corner
	if grid[row][col+size] != '#':
		return False
	elif grid[row+size][col] != '#':
		return False
	elif grid[row+size][col+size] != '#':
		return False
	return True


def get_input(path):
	with open(path, 'r') as file:
		data = [line.strip() for line in file.readlines()]
	return data


if __name__ == '__main__':
	main()