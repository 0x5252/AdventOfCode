def find_next_letter(cur_letter_id: int, x: int, y: int, direction: str):
    if cur_letter_id == 3:
        return True
    word_found = False
    word_to_find = "XMAS"
    match direction:
        case "u":
            next_y = y - 1
            next_x = x
        case "ur":
            next_y = y - 1
            next_x = x + 1
        case "r":
            next_y = y
            next_x = x + 1
        case "dr":
            next_y = y + 1
            next_x = x + 1
        case "d":
            next_y = y + 1
            next_x = x
        case "dl":
            next_y = y + 1
            next_x = x - 1
        case "l":
            next_y = y
            next_x = x - 1
        case "ul":
            next_y = y - 1
            next_x = x - 1
        case _:
            next_y = y
            next_x = x
    if word_to_find[cur_letter_id + 1] == DATA[next_y][next_x]:
        word_found = find_next_letter(cur_letter_id + 1, next_x, next_y, direction)
    return word_found


def find_xmas(y: int, x: int) -> int:
    xmas_found = 0
    if y - 3 >= 0:  # Search upwords
        xmas_found += 1 if find_next_letter(0, x, y, "u") else 0
    if y + 3 <= DATA_Y:  # Search downwords
        xmas_found += 1 if find_next_letter(0, x, y, "d") else 0
    if x - 3 >= 0:  # Search left
        xmas_found += 1 if find_next_letter(0, x, y, "l") else 0
    if x + 3 <= DATA_X:  # Search right
        xmas_found += 1 if find_next_letter(0, x, y, "r") else 0
    if x - 3 >= 0 and y - 3 >= 0:  # Search up left
        xmas_found += 1 if find_next_letter(0, x, y, "ul") else 0
    if x - 3 >= 0 and y + 3 <= DATA_Y:  # Search down left
        xmas_found += 1 if find_next_letter(0, x, y, "dl") else 0
    if x + 3 <= DATA_X and y - 3 >= 0:  # Search up right
        xmas_found += 1 if find_next_letter(0, x, y, "ur") else 0
    if x + 3 <= DATA_X and y + 3 <= DATA_Y:  # Search down right
        xmas_found += 1 if find_next_letter(0, x, y, "dr") else 0
    return xmas_found


with open("./input") as fp:
    DATA = fp.readlines()

DATA_X = len(DATA[0]) - 2
DATA_Y = len(DATA) - 1

output = 0
for i in range(len(DATA)):
    for j in range(len(DATA[0])):
        if DATA[i][j] == "X":
            output += find_xmas(i, j)

print(output)
