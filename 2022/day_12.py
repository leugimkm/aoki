

def neighbor(x, y, h, w):
    for i, j in (
        (x - 1, y),
        (x + 1, y),
        (x, y - 1),
        (x, y + 1),
    ):
        if 0 <= i < h and 0 <= j < w:
            yield (i, j)


def is_valid(a, b):
    return ord(b.replace("E", "z")) - ord(a.replace("S", "a")) <= 1


def part_one(data):
    t = data
    H = len(data)
    W = len(data[0])
    q = []
    seen = set()
    for i in range(H):
        for j in range(W):
            if t[i][j] == "S":
                q.append((0, i, j))
    for m, x, y in q:
        if t[x][y] == "E":
            break
        for i, j in neighbor(x, y, H, W):
                if is_valid(t[x][y], t[i][j]) and (i, j) not in seen:
                    seen.add((i, j))
                    q.append((m + 1, i, j))
    return m


def part_two(data):
    t = data
    H = len(data)
    W = len(data[0])
    q = []
    seen = set()
    for i in range(H):
        for j in range(W):
            if t[i][j] in "Sa":
                q.append((0, i, j))
    for m, x, y in q:
        if t[x][y] == "E":
            break
        for i, j in neighbor(x, y, H, W):
                if is_valid(t[x][y], t[i][j]) and (i, j) not in seen:
                    seen.add((i, j))
                    q.append((m + 1, i, j))
    return m
