START_POSITION = 50

def solve_part_1(data):
    current = START_POSITION
    value, dial_zero_times = 0, 0
    for line in data:
        print(line)
        value = int(line[1:])
        match line[0]:
            case 'L':
                current = subtract_until_zero_then_add(current, value)
            case 'R':
                current = add_until_ninety_nine_then_start_at_zero(current, value)
        if current == 0:
            dial_zero_times += 1

    return dial_zero_times

def subtract_until_zero_then_add(current, value):
    res = current - (value % 100)
    if res >= 0:
        return res
    else:
        return 100 - abs(res)

def add_until_ninety_nine_then_start_at_zero(current, value):
    res = current + value
    if res < 99:
        return res
    else:
        return res % 100
