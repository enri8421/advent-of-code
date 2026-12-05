import sys

lines = sys.stdin.read().splitlines()


def check_report_is_almost_valid(report: list):
    if len(report) < 3:
        raise ValueError("Something is wrong")
    if check_report_is_valid(report):
        return True
    n = len(report)
    for idx in range(n):
        report_idx = report[:idx] + report[idx + 1 :]
        if check_report_is_valid(report_idx):
            return True
    return False


def check_report_is_valid(report: list):
    if len(report) < 2:
        raise ValueError("Something is wrong")
    sign = report[1] - report[0]
    if sign == 0:
        return False

    report_increasing = sign > 0
    curr_level = report[0]
    for level in report[1:]:
        difference = level - curr_level
        abs_difference = abs(difference)
        increasing = difference > 0
        if increasing != report_increasing:
            return False
        if abs_difference not in [1, 2, 3]:
            return False
        curr_level = level
    return True


res = 0
for line in lines:
    report = list(map(int, line.removesuffix("\n").split(" ")))
    res += int(check_report_is_almost_valid(report))

print(res)
