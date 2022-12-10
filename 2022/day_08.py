

def _parse_data(data):
    return [[int(x)  for x in line] for line in data]


def part_one(data):
    t = _parse_data(data)
    k = 0
    for i in range(len(t)):
        for j in range(len(t[i])):
            m = t[i][j]
            if (
                all(t[i][x] < m for x in range(j))
                or all(t[i][x] < m for x in range(j+1, len(t[i])))
                or all(t[x][j] < m for x in range(i))
                or all(t[x][j] < m for x in range(i+1, len(t)))
            ):
                k += 1
    return k


def part_two(data):
    t = _parse_data(data)
    k = 0
    for i in range(len(t)):
        for j in range(len(t[i])):
            m = t[i][j]
            L = R = U = D = 0
            for x in range(j - 1, -1, -1):
                L += 1
                if t[i][x] >= m:
                    break
            for x in range(j + 1, len(t[i])):
                R += 1
                if t[i][x] >= m:
                    break
            for x in range(i - 1, -1, -1):
                U += 1
                if t[x][j] >= m:
                    break
            for x in range(i + 1, len(t)):
                D += 1
                if t[x][j] >= m:
                    break
            k = max(k, U * D * L * R)
    return k
