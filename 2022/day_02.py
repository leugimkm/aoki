

def _parse_data(data):
    return [line.split() for line in data]


def part_one(data):
    data = _parse_data(data)
    s = 0
    d = {0: 3, 1: 6, 2: 0}
    a, b = "ABC", "XYZ"
    for e, p in data:
        i = a.index(e)
        j = b.index(p)
        s += d[(j - i) % 3] + (j + 1)
    return s


def part_two(data):
    data = _parse_data(data)
    s = 0
    a, b = "ABC", "XYZ"
    d = {0: 0, 1: 3, 2: 6}
    for e, p in data:
        i = a.index(e)
        j = b.index(p)
        s += d[j] + 1
        if j == 0:
            s += (i - 1) % 3
        elif j == 1:
            s += i
        else:
            s += (i + 1) % 3
    return s
