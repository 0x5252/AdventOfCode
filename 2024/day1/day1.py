left_list = []
right_list = []
with open("./input") as fp:
    for line in fp:
        line_entries = line[:-1].split("   ")
        left_list.append(int(line_entries[0]))
        right_list.append(int(line_entries[-1]))

left_list = sorted(left_list)
right_list = sorted(right_list)

output = 0
for i in range(len(left_list)):
    output += abs(left_list[i] - right_list[i])

print(output)
