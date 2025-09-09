class CheckPos:
    def __init__(self, number: int):
        self.number = number
        self.checked = False
        self.dependencies = set(print_rules_reversed.get(number, []))

    def check_position(self, possible_dependencies: list[int]) -> list[int]:
        self.checked = True
        if numbers_required := (self.dependencies & set(possible_dependencies)):
            return list(numbers_required)
        return []


make_dict = True
print_rules: dict[int, list[int]] = {}
print_rules_reversed: dict[int, list[int]] = {}
# update_report: list[list[int]] = []
updates_to_fix: list[list[int]] = []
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
            if not print_rules_reversed.get(print_rule[1]):
                print_rules_reversed[print_rule[1]] = []
            print_rules_reversed[print_rule[1]].append(print_rule[0])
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
            if not update_correct:
                updates_to_fix.append(update_report)


# 1. Create dict
# 2. Find correct updates
# 3. output += line[int(len(line)/2)]
def get_dependencies(number: int, possible_dependencies: list[int]) -> list[int]:
    return list(set(print_rules_reversed.get(number, [])) & set(possible_dependencies))


output = 0
output_lists = []
for false_update in updates_to_fix:
    # tmp_dict = []
    # update_class_list = [CheckPos(page) for page in false_update]
    #
    # for class_number in update_class_list:
    #     class_number.check_position([class_number.number for class_number in update_class_list])

    # while any(class_num.checked == False for class_num in update_class_list):
    new_list = []
    while false_update:
        current_page = false_update.pop(0)
        page_dependencies = get_dependencies(current_page, false_update)
        position_in_new_list = next(
            (
                index
                for index, page_info in enumerate(new_list)
                if current_page in page_info[1]
            ),
            -1,
        )
        if position_in_new_list == -1:
            new_list.append((current_page, page_dependencies))
        else:
            new_list = (
                new_list[:position_in_new_list]
                + [(current_page, page_dependencies)]
                + new_list[position_in_new_list:]
            )
    output += new_list[(len(new_list) - 1) // 2][0]
    output_lists.append([tmp[0] for tmp in new_list])
print(output_lists)
print(output)

# for index, number in enumerate(false_update):
#     if number in tmp_dict:
#         continue
#     numbers_requirement = set(print_rules_reversed.get(number, []))
#     numbers = set(false_update[index + 1 :]) & numbers_requirement


"""
Go through list from start to finish
For number in list
    check other numbers if they are required for the current number
    if yes
        write in front
        check if other number needs to be infront
    if no
        append
"""
