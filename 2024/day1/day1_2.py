left_list = []
right_list = []
with open("./input") as fp:
    for line in fp:
        line_entries = line[:-1].split("   ")
        left_list.append(int(line_entries[0]))
        right_list.append(int(line_entries[-1]))

left_list = sorted(left_list)
right_list = sorted(right_list)

right_dict = {}
for entry in right_list:
    if entry not in right_dict:
        right_dict[entry] = 0
    right_dict[entry] += 1

output = 0
for entry in left_list:
    output += right_dict.get(entry, 0) * entry
print(output)
