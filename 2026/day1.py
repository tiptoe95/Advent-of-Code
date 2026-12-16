#!/usr/bin/python3


from collections import defaultdict
from functools import reduce


def main():
	data = get_input('inputs/input_day1.txt')
	print(f"Part 1:")
	part1(data)
	print(f"Part 2:")
	part2(data)
	return


def part1(data):
	d = defaultdict(int)
	for id in data:
		d[id] += 1
	sorted_d = dict(sorted(d.items(), key=lambda x:x[1], reverse=True))
	common_ids = [int(key) for key,val in sorted_d.items()][:3]
	ans = reduce(lambda a, b: a * b, common_ids, 1)
	print(ans)
	return


def part2(data):
	d = defaultdict(int)
	for id in data:
		d[id] += 1
	sorted_d = dict(sorted(d.items(), key=lambda x:x[1]))
	common_ids = [int(key) for key,val in sorted_d.items()][:3]
	ans = reduce(lambda a, b: a * b, common_ids, 1)
	print(ans)
	return


def get_input(path):
	with open(path, 'r') as input_file:
		data = [line.strip() for line in input_file.readlines()]
	return data


if __name__ == '__main__':
	main()