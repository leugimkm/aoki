

def _parse_data(data):
    return data[0]


def part_one(data):
    data = _parse_data(data)
    return sum(1 if c == "(" else -1 for c in data)


def part_two(data):
    data = _parse_data(data)
    k = 0
    for i, c in enumerate(data, 1):
        k = k + 1 if c == "(" else k - 1
        if k < 0:
            return i
