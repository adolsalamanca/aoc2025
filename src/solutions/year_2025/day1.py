def solve_1(data):
    current = 50
    value, dial_zero_times = 0, 0
    for line in data:
        value = int(line[1:])
        print(line)
        match line[0]:
            case 'L':
                current = subtract_until_zero_then_add(current, value)
                print(current)
            case 'R':
                current = add_until_ninety_nine_then_start_at_zero(current, value)
                print(current)
        if current == 0:
            dial_zero_times += 1

    return dial_zero_times

def subtract_until_zero_then_add(current, value):
    res = current - value
    if res >= 0:
        return res
    else:
        return 100 - abs(res)

def add_until_ninety_nine_then_start_at_zero(current, value):
    res = current + value
    if res < 99:
        return res
    else:
        return res - 100
