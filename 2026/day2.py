#!/usr/bin/python3


#


def main():
	data = get_input(r'inputs/input_day2.txt')
	program = data[0]
	ans1 = part1(program)
	print(f"Part 1: {ans1}")
	ans2 = part2(program)
	print(f"Part 2: {ans2}")
	return


def test():
	assert part1("obbvb") == 16
	assert part1("roygbv") == 11
	assert part1("vbgyor") == 30
	assert part1("vvvvvv") == 35


def part1(program):
	robot1 = Robot(program)
	steps = robot1.run_program()
	return steps


def part2(program):
	order = "rvbgyo"
	long_program = ''.join([x*program.count(x) for x in order])
	robot2 = Robot(long_program)
	steps = robot2.run_program()
	return steps


class Robot():
	def __init__(self, program):
		self.pattern = "roygbv"
		self._history = list()
		self._program = program
		self._pos = 0
		return

	def run_program(self):
		for color in self._program:
			self.move_to(color)
		return self.total_steps()

	def move_to(self, color):
		steps = 1
		while self.pattern[(self._pos + steps) % len(self.pattern)] != color:
			steps += 1
			if steps > 2 * len(self.pattern):
				raise ValueError(f"{color!r} is not in pattern")
		self._pos = (self._pos + steps) % len(self.pattern)
		self._history.append(steps)
		return steps

	def total_steps(self):
		return sum(self._history)


def get_input(path):
	with open(path, 'r') as file:
		data = [line.strip() for line in file.readlines()]
	return data


if __name__ == '__main__':
	main()