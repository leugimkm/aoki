

def _parse_data(data):
    return data[0]


def part_one(data):
    data = _parse_data(data)
    k = 0
    for i in range(len(data)):
        if len(set(data[i:i+4])) == 4:
            k = i + 4
            break
    return k


def part_two(data):
    data = _parse_data(data)
    k = 0
    for i in range(len(data)):
        if len(set(data[i:i+14])) == 14:
            k = i + 14
            break
    return k
