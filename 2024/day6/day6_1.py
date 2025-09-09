# Notes
"""
. = Clear Vision
# = Obstructions
^ > < v = Position of guard and look direction
"""
DIRECTION_DICT = {"^": 0, ">": 1, "v": 2, "<": 3}


class Field:
    def __init__(self, character: str):
        self.visited = True if character in ["^", ">", "v", "<"] else False
        if character == "#":
            self.collission = True
        else:
            self.collission = False

    def check_visit(self) -> bool:
        if not self.visited:
            self.visited = True
            return False
        return True


class Player:
    def __init__(self, direction: str, x: int, y: int):
        self.direction = DIRECTION_DICT.get(direction)
        self.in_field = True if self.direction != None else False
        self.fields_visited = 1
        self.x_pos = x
        self.y_pos = y

    def move(self):
        match self.direction:
            case 0:
                new_x = self.x_pos
                new_y = self.y_pos - 1
            case 1:
                new_x = self.x_pos + 1
                new_y = self.y_pos
            case 2:
                new_x = self.x_pos
                new_y = self.y_pos + 1
            case _:
                new_x = self.x_pos - 1
                new_y = self.y_pos
        if new_x < 0 or new_y < 0:
            self.in_field = False
        else:
            try:
                if PLAYFIELD[new_y][new_x].collission and self.direction != None:
                    self.direction = (self.direction + 1) % 4
                else:
                    self.fields_visited += (
                        1 if not PLAYFIELD[new_y][new_x].check_visit() else 0
                    )
                    self.x_pos = new_x
                    self.y_pos = new_y
            except IndexError:
                self.in_field = False


with open("./input") as fp:
    data = fp.readlines()


# Create Playfield and find starting pos
guard = Player("X", -1, -1)
PLAYFIELD: list[list[Field]] = []
for y in range(len(data)):
    cur_row = []
    for x in range(len(data[0]) - 1):
        print(data[y][x], end="")
        cur_row.append(Field(data[y][x]))
        if data[y][x] in ["^", ">", "v", "<"]:
            guard = Player(data[y][x], x, y)
    print()
    PLAYFIELD.append(cur_row)

while guard.in_field:
    # print("X:", guard.x_pos, "Y:", guard.y_pos)
    guard.move()

print(guard.fields_visited)
