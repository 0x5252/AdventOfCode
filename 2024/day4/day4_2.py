with open("./input") as fp:
    DATA = fp.readlines()

DATA_X = len(DATA[0]) - 2
DATA_Y = len(DATA) - 1
REQUIRED_CHARS = ["M", "S"]

test_1 = DATA[2][DATA_X]
test_2 = DATA[DATA_Y][2]
output = 0
for i in range(1, DATA_Y):
    for j in range(1, DATA_X):
        if i == 1 or i == DATA_Y - 1:
            print(DATA[i][j], end="")
        if DATA[i][j] == "A":
            substring_1 = DATA[i - 1][j - 1] + DATA[i + 1][j + 1]
            if all(character in substring_1 for character in REQUIRED_CHARS):
                substring_2 = DATA[i - 1][j + 1] + DATA[i + 1][j - 1]
                if all(character in substring_2 for character in REQUIRED_CHARS):
                    output += 1
                    # substring_3 = DATA[i - 1][j] + DATA[i + 1][j]
                    # if not all(
                    #     character in substring_3 for character in REQUIRED_CHARS
                    # ):
                    #     substring_4 = DATA[i][j - 1] + DATA[i][j + 1]
                    #     if not all(
                    #         character in substring_4 for character in REQUIRED_CHARS
                    #     ):
                    # print(DATA[i - 1][j - 1 : j + 2])
                    # print(DATA[i][j - 1 : j + 2])
                    # print(DATA[i + 1][j - 1 : j + 2])
                    # print("----")
    if i == 1 or i == DATA_Y - 1:
        print()

print(output)
