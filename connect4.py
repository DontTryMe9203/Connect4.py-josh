import random

"""
CONNECT 4:
-----------
1. Board Logic:
    Creation of Board (should be 7 columns, 6 rows)
    Putting Peices in Board: (ACCOUNT FOR GRAVITY)
    Print the Board
2. Player Logic:
    Choose 1st Player
    Input Player Column Choice
3. Game Logic:
    Switching Turns
    CHECKS FOR 4 IN A ROW (HARDEST)
"""


# Make sure to remember that each def is part of the big running thing,
# so make sure that they are taking in the right thing,
# and returing the right thing!


# NEIGHBORS FUNCTION:::::::::::::NEIGHBORS FUNCTION:::::::::::NEIGHBORS FUNCTION
# movements = [[(-1,-1), (-1,0), (-1,1)], [(0,-1), (0,0), (0,1)], [(1,-1), (1,0), (1,1)]]
# sp = (row,col)
# neighbors = []
# for row in movements:
#     new_row = []
#     for col in row:
#         added = (sp[0] + col[0], sp[1] + col[1])
#         new_row.append(added)
#     neighbors.append(new_row)
# return neighbors


# Had to move up here
player_1 = input("Who is player 1? - ")
player_2 = input("Who is player 2? - ")


def make_board(rows,cols):
	# Create the Board
	board = []
	for row in range(rows):
		board_temp = []
		for col in range(cols):
			board_temp.append(".")
		board.append(board_temp)
	return board


def print_board(board):
	# Print the Board (Prettily)
	for rows in board:
		print(rows)
		print()
	return ""


def choose_first_player(player_1, player_2):
	# Determine first player through random
	global turn
	global p1_m
	global p2_m
	global X_or_O
	first = random.randint(1, 2)
	if first == 1:
		turn = player_1
		p1_m = "X"
		X_or_O = "X"
	if first == 2:
		turn = player_2
		p2_m = "O"
		X_or_O = "O"
	return turn, X_or_O


COUNT_1 = 0
def input_player_column_choice(turn):
	# throw an input as a variable
	# take that, and update putting peices in board w/ it (return which column)
	global COUNT_1
	move = input(f"Which column does {turn} want to put their peice in? - ")
	COUNT_1 += 1
	return int(move)


def switch_turns():
	# create a counter in the input column choice
	# with that counter, check if the % of the counter == 0 or else
	global X_or_O
	if COUNT_1 % 2 == 0:
		X_or_O = "O"
		turn = player_2
	else:
		X_or_O = "X"
		turn = player_1
	return turn, X_or_O


COUNT_2 = 5
BOARD = make_board(6,7)
# DECENTLY DIFFICULT
def putting_peices_in_board(move):
	# create a for loop with the previous function (input_p_c_c)
	# update the grid
	global COUNT_2
	global BOARD
	global X_or_O
	for j in range(move,move + 1,1):
		COUNT_2 = 5
		for i in range(0,1,1):
			if BOARD[COUNT_2][move - 1] == ".":
				BOARD[COUNT_2][move - 1] = X_or_O
			elif BOARD[COUNT_2][move - 1] != ".":
				COUNT_2 -=1
				continue
	return ""


# DIFFICULT, DANGER, LONG TASK, DON'T BE AFRAID TO ASK FOR HELP
def check_for_win():
	# scan each row for 4 conecutive X's or O's
	# if there is at least one, check if the neighbors (ONLY THESE: 
	# [[(-1,-1), (-1,0), (-1,1)], [(0,0)], [(1,-1), (1,0), (1,1)]])
	# top left,   top,  top right, center,  b left  bottom  b right
	# if yes, check neighbor of it in that direction (LOT OF IF STATEMENTS)
	# if yes again, check neighbor of it in that direction AGAIN
	# if yes AGAIN, check neighbor of it in that direction AGAIN
	# if yes AgAiN, return the winner based on if it was X's or O's
	return ""


def run():
	# ask for players names
	# choose the first player
	# print the board
	# RUNNING:
	# 	check if win == True
	# 	print the board
	# 	input for peice placing
	# 	place the peice
	# 	switch turns
	choose_first_player(player_1, player_2)
	for i in range(1, 42, 1):
		print(f"Turn: {i}")
		if check_for_win == True:
			break
		print(print_board(BOARD))
		print(putting_peices_in_board(input_player_column_choice(switch_turns()[0])))
		switch_turns()
	return "DRAW: Nobody won"
print(run())
print(f"WINNER: player")