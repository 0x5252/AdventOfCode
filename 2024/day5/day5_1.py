make_dict = True
print_rules: dict[int, list[int]] = {}
# update_report: list[list[int]] = []
output = 0
with open("./input") as fp:
    # data = fp.readlines()
    for line in fp:
        if line == "\n":
            make_dict = False
            continue
        if make_dict:
            print_rule = [int(page) for page in line.split("|")]
            if not print_rules.get(print_rule[0]):
                print_rules[print_rule[0]] = []
            print_rules[print_rule[0]].append(print_rule[1])
        else:
            update_correct = True
            update_report = [int(page) for page in line.split(",")]
            for index, page in enumerate(update_report):
                numbers_to_check = update_report[:index]
                pages_from_rules = print_rules.get(page)
                if pages_from_rules:
                    if any(
                        number_to_check in pages_from_rules
                        for number_to_check in numbers_to_check
                    ):
                        update_correct = False
                if not update_correct:
                    break
            if update_correct:
                output += update_report[(len(update_report) - 1) // 2]

# 1. Create dict
# 2. Find correct updates
# 3. output += line[int(len(line)/2)]

print(output)
