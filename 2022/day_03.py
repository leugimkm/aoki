

def _f(c):
    return (ord(c) - 96) if c.islower() else (ord(c) - 38)


def part_one(data):
    t = []
    for s in data:
        a = s[:len(s)//2]
        b = s[len(s)//2:]
        t.append(*list(set(a) & set(b)))
    return sum(_f(c) for c in t)


def part_two(data):
    t = []
    for i in range(0, len(data), 3):
        a, b, c = data[i: i+3]
        t.append(*list(set(a) & set(b) & set(c)))
    return sum(_f(c) for c in t)


def part_one_alt(data):
    return sum(
        _f(*set(s[:len(s)//2]).intersection(s[len(s)//2:]))
        for s in data
    )


def part_two_alt(data):
    return sum(
        _f(*set(data[i:i+3][0]).intersection(*data[i:i+3][1:]))
        for i in range(0, len(data), 3)
    )
