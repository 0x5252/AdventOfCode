# Valid report not working
def valid_report(report: list[int]) -> int:
    increasing = True if report[0] < report[-1] else False
    for i in range(len(report) - 1):
        if increasing:
            if report[i] > report[i + 1]:
                return i
        else:
            if report[i] < report[i + 1]:
                return i
        if abs(report[i] - report[i + 1]) not in [1, 2, 3]:
            return i
    return -1


with open("./input") as fp:
    data = fp.readlines()

output = 0
for report in data:
    report_values = [int(value) for value in report[:-1].split(" ")]
    # print(report_values)
    first_test = valid_report(report_values)
    if first_test != -1:
        fix_first_possible_issue = (
            report_values[:first_test] + report_values[first_test + 1 :]
        )
        second_test = valid_report(fix_first_possible_issue)
        if second_test != -1:
            fix_second_possible_issue = (
                report_values[: first_test + 1] + report_values[first_test + 2 :]
            )
            last_test = valid_report(fix_second_possible_issue)
            if last_test == -1:
                output += 1
        else:
            output += 1
    else:
        output += 1
    # errors_incr = 0
    # errors_decr = 0
    #
    # for i in range(len(report_values) - 1):
    #     if report_values[i] > report_values[i+1]:
    #         errors_incr += 1
    #     if report_values[i] < report_values[i+1]:
    #         errors_incr += 1
    #     if abs(report_values[i] - report_values[i+1]) not in [1,2,3]:
    #         errors_incr += 1
    #         errors_decr += 1

    # level_diff_in_range = True
    # for i in range(len(report_values) - 1):
    #     if abs(report_values[i] - report_values[i + 1]) not in [1, 2, 3]:
    #         level_diff_in_range = False
    # if level_diff_in_range:
    #     output += 1

print(output)
