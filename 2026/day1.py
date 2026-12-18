#!/usr/bin/python3


from collections import defaultdict, Counter
from functools import reduce
from pathlib import Path
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation


def main():
	data = get_input('inputs/input_day1.txt')
	ans1 = part1(data)
	ans2 = part2(data)
	print(f"Part 1: {ans1}")
	print(f"Part 2: {ans2}")
	histogram(data)
	return


def part1(data):
	d = defaultdict(int)
	for x in data:
		d[x] += 1
	sorted_d = dict(sorted(d.items(), key=lambda x:x[1], reverse=True))
	common_ids = [int(key) for key,val in sorted_d.items()][:3]
	ans = reduce(lambda a, b: a * b, common_ids, 1)
	return ans


def part2(data):
	d = defaultdict(int)
	for x in data:
		d[x] += 1
	sorted_d = dict(sorted(d.items(), key=lambda x:x[1]))
	common_ids = [int(key) for key,val in sorted_d.items()][:3]
	ans = reduce(lambda a, b: a * b, common_ids, 1)
	return ans


def histogram(data, interval=100):
	final_max = max(Counter(data).values())

	c, f, y_max = Counter(), Counter(), 1
	for x in data:
		if c[x]:
			f[c[x]] -= 1
		c[x] += 1
		f[c[x]] += 1
		y_max = max(y_max, f[c[x]])

	counts, freq = Counter(), Counter()
	xs = list(range(1, final_max+1))

	fig, ax = plt.subplots()
	bars = ax.bar(xs, [0]*len(xs))
	ax.set_xlim(0.5, final_max+0.5)
	ax.set_ylim(0, y_max+1)
#	ax.set_yscale("log")
	ax.set_xticks(xs)
	ax.set_xlabel("ID frequency")
	ax.set_ylabel("IDs")
	title = ax.set_title("")

	def update(i):
		x = data[i]
		if counts[x]:
			freq[counts[x]] -= 1
		counts[x] += 1
		freq[counts[x]] += 1
		for bar, n in zip(bars, xs):
			bar.set_height(freq[n])
		title.set_text(f"Read ID {x} ({i+1}/{len(data)})")
		return (*bars, title)

	anim = FuncAnimation(fig, update, frames=len(data), interval=interval, repeat=False, blit=True)
	anim.save("day1.gif", writer="pillow", fps=30)
	return anim


def get_input(path):
	text = Path(path).read_text()
	data = [int(x) for x in text.split()]
	return data


if __name__ == '__main__':
	main()