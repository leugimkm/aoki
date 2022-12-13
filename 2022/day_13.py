

def _parse_data(data):
    t, tmp = [], []
    for row in data:
        if row:
            tmp.append(row.strip())
        else:
            t.append(tmp)
            tmp = []
    t.append(tmp)
    return t


def _parse_data_two(data):
    return [eval(row) for row in data if row]


def f(x, y):
    if type(x) == int:
        if type(y) == int:
            return x - y
        else:
            return f([x], y)
    else:
        if type(y) == int:
            return f(x, [y])
    for a, b in zip(x, y):
        v = f(a, b)
        if v:
            return v
    return len(x) - len(y)


def part_one(data):
    data = _parse_data(data)
    t = []
    for i, (l, r) in enumerate(data, 1):
        l, r = eval(l), eval(r)
        if f(l, r) < 0:
            t.append(i)
    return sum(t)


def part_two(data):
    data = _parse_data_two(data)
    idx2, idx6 = 1, 2
    for p in data:
        if f(p, [[2]]) < 0:
            idx2 += 1
            idx6 += 1
        elif f(p, [[6]]) < 0:
            idx6 += 1
    return idx2 * idx6

