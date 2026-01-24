#


#


def part1(ranges):
    invalid_ids = list()
    for id_range in ranges:
        start, stop = map(int, id_range.split('-'))
        for poss_id in range(start, stop+1):
            if not validate_id_1(poss_id):
                invalid_ids.append(poss_id)
    invalid_sum = sum(invalid_ids)
    return invalid_sum


def part2(ranges):
    invalid_ids = list()
    for id_range in ranges:
        start, stop = map(int, id_range.split('-'))
        for poss_id in range(start, stop+1):
            if not validate_id_2(poss_id):
                invalid_ids.append(poss_id)
    invalid_sum = sum(invalid_ids)
    return invalid_sum


def validate_id_1(poss_id):
    str_id = str(poss_id)
    mid_idx = len(str_id) // 2
    str_a, str_b = str_id[:mid_idx], str_id[mid_idx:]
    if str_a != str_b:
        return True
    else:
        return False


def validate_id_2(poss_id):
    str_id = str(poss_id)
    for i in range(1, len(str_id)//2 + 1):
        slices = chop_str(str_id, i)
        if len({x for x in slices}) == 1:
            return False
    return True


def chop_str(string, size):
    seq = list()
    while string:
        seq.append(string[:size])
        string = string[size:]
    return seq


def get_input():
    input_file = r"./inputs/day2_input.txt"
    with open(input_file) as f:
        data = f.readline().strip()
    return data


def main():
    ranges = get_input().split(',')
    invalid_sum = part1(ranges)
    print(f"Part 1: {invalid_sum}")
    invalid_sum = part2(ranges)
    print(f"Part 2: {invalid_sum}")
    return


def test():
    test_strings = [
        '12121212',
        '12345678',
        '12341234',
        '456456456',
        '55555'
    ]
    for string in test_strings:
        validate_id_2(string)


if __name__ == '__main__':
    main()
    #test()