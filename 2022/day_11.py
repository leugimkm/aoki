

def _prev(data):
    t, tmp = [], []
    for row in data:
        if row:
            tmp.append(row.strip())
        else:
            t.append(tmp)
            tmp = []
    t.append(tmp)
    return t


def _parse_data(data):
    data = _prev(data)
    t = []
    for line in data:
        _, b, c, d, e, f = line
        b = list(map(int, b.split(": ")[1].split(", ")))
        c = c.split("= ")[1]
        d = int(d.split()[-1])
        e = int(e.split()[-1])
        f = int(f.split()[-1])
        t.append([b, c, d, e, f])
    return t


def part_one(data):
    N = 20
    data = _parse_data(data)
    ms = [0] * len(data)
    for _ in range(N):
        for i, m in enumerate(data):
            for wl in m[0]:
                wl = eval(f"lambda old: {m[1]}")(wl)
                wl //= 3
                idx = -2 if wl % m[2] == 0 else -1
                data[m[idx]][0].append(wl)
            ms[i] += len(m[0])
            m[0] = []
    ms = sorted(ms)[::-1]
    x, y, *_ = ms
    return x * y


def part_two(data):
    N = 10_000
    data = _parse_data(data)
    mod = 1
    for x in data:
        mod *= x[2]
    ms = [0] * len(data)
    for _ in range(N):
        for i, m in enumerate(data):
            for wl in m[0]:
                wl = eval(f"lambda old: {m[1]}")(wl)
                wl %= mod
                idx = -2 if wl % m[2] == 0 else -1
                data[m[idx]][0].append(wl)
            ms[i] += len(m[0])
            m[0] = []
    ms = sorted(ms)[::-1]
    x, y, *_ = ms
    return x * y
