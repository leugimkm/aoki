

def _parse_data(data):
    return [list(map(int, line.split("x"))) for line in data]


def f(l, w, h):
    return 2*l*w + 2*w*h + 2*h*l


def g(l, w, h):
    return min(l*w, w*h, h*l)


def part_one(data):
    data = _parse_data(data)
    return sum(f(x, y, z) + g(x, y, z) for (x, y, z) in data)


def prod_(xs):
    p = 1
    for x in xs:
        p *= x
    return p


def f_(xs):
    x, y = sorted(xs)[:2]
    return x*2 + y*2


def part_two(data):
    data = _parse_data(data)
    return sum(f_(xs) + prod_(xs) for xs in data)
