

def _f(s):
    return tuple(map(int, s.split("-")))


def _g(a, b):
    return set(range(a, b+1))


def _h(s):
    a, b = s.split(",")
    return _g(*_f(a)), _g(*_f(b))


def part_one(data):
    k = 0
    for line in data:
        x, y = _h(line)
        if x.issubset(y) or x.issuperset(y):
            k += 1
    return k


def part_two(data):
    k = 0
    for line in data:
        x, y = _h(line)
        if x.intersection(y):
            k += 1 
    return k
