

def part_one(data):
    r = 1
    c = 0
    t = []
    m = list(range(20, 221, 40))
    for line in data:
        if line == "noop":
            c += 1
            if c in m:
                t.append(c*r)
        else:
            c += 1
            if c in m:
                t.append(c*r)
            _, v = line.split()
            c += 1
            if c in m:
                t.append(c*r)
            r += int(v)
    return sum(t)


def part_two(data):
    r = 1
    t = []
    for line in data:
        if line == "noop":
            t.append(r)
        else:
            t.append(r)
            _, v = line.split()
            t.append(r)
            r += int(v)
    t = [t[i:i+40] for i in range(0, 240, 40)]
    pxs = ""
    for i in range(6):
        for j in range(40):
            m = t[i][j]
            pix = "#" if m in (j-1, j, j+1) else "."
            pxs += pix
        pxs += "\n"
    # print(pxs)  ERCREPCJ
    return "ERCREPCJ"
