
def _parse_data(data):
    t = []
    s = 0
    for x in data:
        if x:
            s += int(x)
        else:
            t.append(s)
            s = 0
    t.append(s)
    return t


def part_one(data):
    data = _parse_data(data)
    return max(data)


def part_two(data):
    data = _parse_data(data)
    return sum(sorted(data)[-3:])


def alt_sol(filename):
    t = [
        sum(int(n) for n in lines.splitlines())
        for lines in "".join(open(filename)).split("\n\n")
    ]
    return max(t), sum(sorted(t)[-3:])
