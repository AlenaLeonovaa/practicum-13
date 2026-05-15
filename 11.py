board = [list(input("ввести строку без пробелов").strip()) for _ in range(9)]

for row in board:
  seen = set()
  for cell in row:
    if cell != ".":
      if cell in seen:
        print ('false')
        exit()
      seen.add(cell)

for col in range(9):
  seen = set()
  for row in range(9):
    cell = board[row][col]
    if cell != '.':
      if cell in seen:
        print('false')
        exit()
      seen.add(cell)

for block_row in range(0, 9, 3):
    for block_col in range(0, 9, 3):
        seen = set()
        for i in range(block_row, block_row + 3):
            for j in range(block_col, block_col + 3):
                cell = board[i][j]
                if cell != '.':
                    if cell in seen:
                        print('false')
                        exit()
                    seen.add(cell)

print('true')
