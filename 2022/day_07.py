

def _parse_data(data):
    pwd, d = [], {}
    for line in data:
        if line.startswith("$ cd"):
            _, _, dir_, = line.split()
            if ".." not in dir_:
                pwd.append(dir_)
                d["/".join(pwd)] = 0
            else:
                pwd.pop()
        elif line.startswith("$") or line.startswith("dir"):
            continue
        else:
            s, _ = line.split()
            for i, dir_ in enumerate(pwd):
                d["/".join(pwd[:i+1])] += int(s)
    return d


def part_one(data):
    data = _parse_data(data)
    return sum(x for x in data.values() if x <= 100_000)


def part_two(data):
    data = _parse_data(data)
    total = data["/"]
    r = 70_000_000 - 30_000_000
    t = []
    for s in data.values():
        if total - s < r:
            t.append(s)
    return min(t)
