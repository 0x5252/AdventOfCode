PATTERN = "mul\\([0-9]{1,3},[0-9]{1,3}\\)"
import re

with open("./input") as fp:
    data = "".join(fp.readlines())

found_multipliers = re.findall(PATTERN, data)
output = 0
for found_multiplier in found_multipliers:
    numbers = [int(number) for number in re.findall("[0-9]{1,3}", found_multiplier)]
    output += numbers[0] * numbers[-1]


print(output)
