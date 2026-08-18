from random import choice

def randomTile():
    if len(emptyTiles) != 0:
        i,j = choice(emptyTiles)
        board[i][j] = 2
        emptyTiles.remove((i, j))
def printTable():
    for i in range(4):
        for j in range(4):
            print(board[i][j], end="  ")
        print("\n", end="")


def gameOver():
    if len(emptyTiles) == 0:
        if up(change=False) == False and down(change=False) == False and right(change=False) == False and left(change=False) == False:
            return True
    return False
def gameWin():
    for row in board:
        for tile in row:
            if tile == 2048:
                return True
    return False

def up(change=True):
    # column by column analysis
    for j in range(4):
        # -----------------------------------------------------------------
        # double merge
        doubleMerge = True
        for i in range(4):
            if board[i][j] == "*":
                doubleMerge = False
                break
        if board[0][j] == board[1][j] and board[2][j] == board[3][j] and doubleMerge:
            if change:
                board[0][j], board[1][j] = (board[0][j] + board[1][j]), (board[2][j] + board[3][j])
                board[2][j], board[3][j] = "*", "*"
                emptyTiles.extend([(2, j), (3, j)])
            else:
                return True
            # both slided and merged
            continue  # go to next row
        # -----------------------------------------------------------------
        # single merge
        for i in range(4):
            try:
                if board[i][j] != "*":
                    n = 1
                    while board[i + n][j] == "*":
                        n += 1
                    if board[i + n][j] == board[i][j]:
                        if change:
                            board[i + n][j] *= 2
                            board[i][j] = "*"
                            emptyTiles.append((i, j))
                        else:
                            return True # for gameOver function
                        # only merged
                        break  # go to sliding
            except:
                break

        if not change:
            return False
        # sliding
        for i in range(4):
            try:
                if board[i][j] == "*":
                    n = 1
                    while board[i + n][j] == "*":
                        n += 1
                    # swaping an empty tile with a number tile
                    board[i][j], board[i + n][j] = board[i + n][j], board[i][j]
                    # ---------------------
                    emptyTiles.remove((i, j))
                    emptyTiles.append((i + n, j))
            except:
                break
        # -----------------------------------------------------------------
def down(change=True):
    # column by column analysis
    for j in range(4):
        # -----------------------------------------------------------------
        # double merge
        doubleMerge = True
        for i in range(4):
            if board[i][j] == "*":
                doubleMerge = False
                break
        if board[0][j] == board[1][j] and board[2][j] == board[3][j] and doubleMerge:
            if change:
                board[2][j], board[3][j] = (board[0][j] + board[1][j]), (board[2][j] + board[3][j])
                board[0][j], board[1][j] = "*", "*"
                emptyTiles.extend([(0, j), (1, j)])
            else:
                return True
            # both slided and merged
            continue  # go to next row
        # -----------------------------------------------------------------
        # single merge
        for i in range(3,-1,-1):
            try:
                if board[i][j] != "*":
                    n = 1
                    while board[i - n][j] == "*":
                        n += 1
                    if i-n < 0:
                        break
                    if board[i - n][j] == board[i][j]:
                        if change:
                            board[i - n][j] *= 2
                            board[i][j] = "*"
                            emptyTiles.append((i, j))
                        else:
                            return True
                        # only merged
                        break  # go to sliding
            except:
                break

        if not change:
            return False
        # sliding
        for i in range(3,-1,-1):
            try:
                if board[i][j] == "*":
                    n = 1
                    while board[i - n][j] == "*":
                        n += 1
                    if i-n < 0:
                        break
                    # swaping an empty tile with a number tile
                    board[i][j], board[i - n][j] = board[i - n][j], board[i][j]
                    # ---------------------
                    emptyTiles.remove((i, j))
                    emptyTiles.append((i - n, j))
            except:
                break
        # -----------------------------------------------------------------
def right(change=True):
    # row by row analysis
    for i in range(4):
        # -----------------------------------------------------------------
        # double merge
        doubleMerge = True
        for j in range(4):
            if board[i][j] == "*":
                doubleMerge = False
                break
        if board[i][0] == board[i][1] and board[i][2] == board[i][3] and doubleMerge:
            if change:
                board[i][2], board[i][3] = (board[i][0] + board[i][1]), (board[i][2] + board[i][3])
                board[i][0], board[i][1] = "*", "*"
                emptyTiles.extend([(i, 0), (i, 1)])
            else:
                return True
            # both slided and merged
            continue # go to next row
        # -----------------------------------------------------------------
        # single merge
        for j in range(3,-1,-1):
            try:
                if board[i][j] != "*":
                    n = 1
                    while board[i][j - n] == "*":
                        n += 1
                    if j-n < 0:
                        break
                    if board[i][j] == board[i][j - n]:
                        if change:
                            board[i][j - n] *= 2
                            board[i][j] = "*"
                            emptyTiles.append((i, j))
                        else:
                            return True
                        # only merged
                        break  # go to sliding
            except:
                break

        if not change:
            return False
        # sliding
        for j in range(3,-1,-1):
            try:
                if board[i][j] == "*":
                    n = 1
                    while board[i][j - n] == "*":
                        n += 1
                    if j-n < 0:
                        break
                    # swaping an empty tile with a number tile
                    board[i][j],board[i][j - n]=board[i][j - n],board[i][j]
                    # ---------------------
                    emptyTiles.remove((i, j))
                    emptyTiles.append((i, j - n))
                    # there is a reason why we don't break here: [2 4 * *]
            except:
                break
        # -----------------------------------------------------------------
def left(change=True):
    # row by row analysis
    for i in range(4):
        # -----------------------------------------------------------------
        # double merge
        doubleMerge = True
        for j in range(4):
            if board[i][j] == "*":
                doubleMerge = False
                break
        if board[i][0] == board[i][1] and board[i][2] == board[i][3] and doubleMerge:
            if change:
                board[i][0], board[i][1] = (board[i][0] + board[i][1]), (board[i][2] + board[i][3])
                board[i][2], board[i][3] = "*", "*"
                emptyTiles.extend([(i, 2), (i, 3)])
            else:
                return True
            # both slided and merged
            continue  # go to next row
        # -----------------------------------------------------------------
        # single merge
        for j in range(4):
            try:
                if board[i][j] != "*":
                    n = 1
                    while board[i][j + n] == "*":
                        n += 1
                    if board[i][j] == board[i][j + n]:
                        if change:
                            board[i][j + n] *= 2
                            board[i][j] = "*"
                            emptyTiles.append((i, j))
                        else:
                            return True
                        # only merged
                        break  # go to sliding
            except:
                break

        if not change:
            return False
        # sliding
        for j in range(4):
            try:
                if board[i][j] == "*":
                    n = 1
                    while board[i][j + n] == "*":
                        n += 1
                    # swaping an empty tile with a number tile
                    board[i][j], board[i][j + n] = board[i][j + n], board[i][j]
                    # ---------------------
                    emptyTiles.remove((i, j))
                    emptyTiles.append((i, j + n))
                    # there is a reason why we don't break here: [* * 4 2]
            except:
                break
        # -----------------------------------------------------------------

board = [
    ["*","*","*","*"],
    ["*","*","*","*"],
    ["*","*","*","*"],
    ["*","*","*","*"]
]
emptyTiles = []
for x in range(4):
    for y in range(4):
        emptyTiles.append((x, y))
randomTile()
randomTile()

# game start
while True:
    printTable()
    inp = input()
    if inp == "W" or inp == "w":
        up()
    elif inp == "S" or inp == "s":
        down()
    elif inp == "D" or inp == "d":
        right()
    elif inp == "A" or inp == "a":
        left()
    elif inp == "Q" or inp == "q":
        break

    if gameWin():
        print("You Have Won The Game")
        break
    if gameOver():
        print("You Have Lost The Game")
        break
    randomTile()