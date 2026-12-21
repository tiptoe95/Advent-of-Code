#!/usr/bin/python3


from helpers.day4_test import EXAMPLES


def main():
	barcodes = get_input('inputs/input_day4.txt')
	return


def part1():
	return


def get_pattern(barcode):
	return


def get_input(path):
	with open(path, 'r') as file:
		data = [x.strip() for x in file.readlines()]
	return data


def test():
	for barcode, instructions in EXAMPLES:
		pattern = get_pattern(barcode)
		assert len(pattern) == instructions, (
				f'Part 1 error for "{barcode}"\nexpected {instructions}, got "{pattern}"')
	return


if __name__ == '__main__':
	test()
	main()