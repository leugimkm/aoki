

def _parse_data(data):
    sep = data.index("") - 1
    crates = list(map(list, zip(*reversed(
        [list(x[1::4]) for x in data[:sep]]
    ))))
    commands = [
        list(map(int, x.split()[1::2]))
        for x in data[sep+2:]
    ]
    t = [[x for x in row if x != " "] for row in crates]
    return t, commands


def part_one(data):
    t, c = _parse_data(data)
    for x, y, z in c:
        for _ in range(x):
            t[z-1].append(t[y-1].pop())
    return "".join(x[-1] for x in t)


def part_two(data):
    t, c = _parse_data(data)
    for x, y, z in c:
        if x == 1:
            t[z-1].append(t[y-1].pop())
        else:
            tmp = [t[y-1].pop() for _ in range(x)]
            for e in tmp[::-1]:
                t[z-1].append(e)
    return "".join(x[-1] for x in t)
