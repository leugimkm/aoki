

def _parse_data(data):
    return data[0]


def f(c, p):
    return {
        "<": (p[0] + 1, p[1]),
        ">": (p[0] - 1, p[1]),
        "^": (p[0], p[1] + 1),
        "v": (p[0], p[1] - 1),
    }[c]


def g(h, p):
    if p in h:
        h[p] += 1
    else:
        h[p] = 1


def part_one(data):
    data = _parse_data(data)
    x = y = 0
    h = {}
    g(h, (x, y))
    for c in data:
        x, y = f(c, (x, y))
        g(h, (x, y))
    return len(h)


def part_two(data):
    data = _parse_data(data)
    x = y = 0
    a = b = 0
    h = {}
    g(h, (x, y))
    g(h, (a, b))
    m = True
    for c in data:
        if m:
            x, y = f(c, (x, y))
            g(h, (x, y))
            m = False
        else:
            a, b = f(c, (a, b))
            g(h, (a, b))
            m = True
    return len(h)
