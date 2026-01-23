#


#


class Dial:

    def __init__(self, init_pos, dial_max):
        self.pos = init_pos
        self.dial_max = dial_max
        self.history = []
        self.zero_count = 0

    def move_cw(self, count):
        for i in range(count):
            self.pos += 1
            if self.pos > self.dial_max:
                self.pos = 0
            if self.pos == 0:
                self.zero_count += 1
        return

    def move_ccw(self, count):
        for i in range(count):
            self.pos -= 1
            if self.pos < 0:
                self.pos = self.dial_max
            if self.pos == 0:
                self.zero_count += 1
        return

    def rotate(self, command):
        direction = command[0]
        count = int(command[1:])
        if direction == 'R':
            self.move_cw(count)
        elif direction == 'L':
            self.move_ccw(count)
        self.history.append(self.pos)
        return


def main():
    input_file = r'./inputs/day1_input.txt'
    rotations = get_input(input_file)

    dial1 = Dial(50, 99)
    for rotation in rotations:
        dial1.rotate(rotation)
    zero_stops = dial1.history.count(0)
    print(f"Part 1: {zero_stops}")

    dial2 = Dial(50, 99)
    for rotation in rotations:
        dial2.rotate(rotation)
    print(f"Part 2: {dial2.zero_count}")
    return


def get_input(input_file):
    with open(input_file, 'r') as f:
        data = [row.strip() for row in f]
    return data

if __name__ == '__main__':
    main()