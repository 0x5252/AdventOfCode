PATTERN = "(mul\\([0-9]{1,3},[0-9]{1,3}\\))|(do\\(\\))|(don't\\(\\))"
import re

with open("./input") as fp:
    data = "".join(fp.readlines())

found_multipliers_and_instructions = re.findall(PATTERN, data)
multiplier_active = True

output = 0

for finding in found_multipliers_and_instructions:
    if finding[2]:
        multiplier_active = False
    elif finding[1]:
        multiplier_active = True
    elif multiplier_active:
        numbers = [int(number) for number in re.findall("[0-9]{1,3}", finding[0])]
        output += numbers[0] * numbers[-1]


print(output)
