# Each line = report
# report = list of levels (numbers)

# Report = save if
## levels perma decrease
## levels perma incr

## level[i] - level[i+1] = 1 <= x <= 3

with open("./input") as fp:
    data = fp.readlines()

output = 0
for report in data:
    report_values = [int(value) for value in report.split(" ")]
    if report_values != sorted(report_values) and report_values != sorted(
        report_values, reverse=True
    ):
        continue

    level_diff_in_range = True
    for i in range(len(report_values) - 1):
        if abs(report_values[i] - report_values[i + 1]) not in [1, 2, 3]:
            level_diff_in_range = False
    if level_diff_in_range:
        output += 1

print(output)
