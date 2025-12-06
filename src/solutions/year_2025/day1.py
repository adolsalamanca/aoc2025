START_POSITION = 50


def solve_part_1(data):
    current = START_POSITION
    value, dial_zero_times = 0, 0
    for line in data:
        value = int(line[1:])
        match line[0]:
            case 'L':
                current, _ = subtract_until_zero_then_add(current, value, False)
            case 'R':
                current, _ = add_until_ninety_nine_then_start_at_zero(current, value, False)
        if current == 0:
            dial_zero_times += 1

    return dial_zero_times


def solve_part_2(data):
    current = START_POSITION
    print('\n')
    print('Origin: {}'.format(current))
    zero_runs = 0
    value, dial_zero_times = 0, 0
    for line in data:
        print('Movement {}'.format(line))
        value = int(line[1:])
        match line[0]:
            case 'L':
                current, zero_runs = subtract_until_zero_then_add(current, value, True)
                print('Destination: {}, Zero_Runs: {}'.format(current, zero_runs))
            case 'R':
                current, zero_runs = add_until_ninety_nine_then_start_at_zero(current, value, True)
                print('Destination: {}, Zero_Runs: {}'.format(current, zero_runs))

        dial_zero_times += zero_runs


    return dial_zero_times


def subtract_until_zero_then_add(current, value, count_runs):
    zero_runs = 0
    res = current - value
    if res > 0:
        return res, 0
    elif res == 0:
        return 0, 1

    if not count_runs:
        return (100 - abs(res))%100, 0
    else:
        # We're counting as a zero_run a movement from zero to the left, and shouldn't be the case.
        first_round = True
        while res < 0:
            if current == 0 and first_round:
                first_round = False
                res += 100
                continue

            zero_runs += 1
            res += 100

        if res == 0:
            zero_runs += 1

        return res, zero_runs


def add_until_ninety_nine_then_start_at_zero(current, value, count_runs):
    zero_runs = 0
    res = current + value
    if res == 0:
        return 0, 1
    elif res < 100:
        return res, 0

    if not count_runs:
        return res % 100, 0
    else:
        while res >= 100:
            zero_runs += 1
            res -= 100
        return res, zero_runs
