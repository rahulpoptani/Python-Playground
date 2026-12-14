'''
Given an m x n grid of characters board and a string word, return true if word exists in the grid.
The word can be constructed from letters of sequentially adjacent cells, where adjacent cells are horizontally or vertically neighboring. The same letter cell may not be used more than once.

Example 1:
Input: board = [["A","B","C","E"],["S","F","C","S"],["A","D","E","E"]], word = "ABCCED"
Output: true

Example 2:
Input: board = [["A","B","C","E"],["S","F","C","S"],["A","D","E","E"]], word = "SEE"
Output: true

Example 3:
Input: board = [["A","B","C","E"],["S","F","C","S"],["A","D","E","E"]], word = "ABCB"
Output: false

Example 4:
Input: board = [["A","B","C","E"],["S","F","E","S"],["A","D","E","E"]], word = "ABCESEEEFS"
Output: true
'''

from typing import List
from Common.Tags import MATRIX, BACKTRACKING

def exist(board, word):
    rows, cols = len(board), len(board[0])

    for sr in range(rows):
        for sc in range(cols):
            if board[sr][sc] != word[0]:
                continue

            seen = {(sr, sc)}                 # dedicated set for this path
            stack = [(sr, sc, 0, seen)]

            while stack:
                r, c, i, seen = stack.pop()

                if i == len(word) - 1:
                    return True

                for nr, nc in [(r-1, c), (r+1, c), (r, c-1), (r, c+1)]:
                    if not (0 <= nr < rows and 0 <= nc < cols):
                        continue              # off the board
                    if (nr, nc) in seen:
                        continue              # already used on this path
                    if board[nr][nc] != word[i+1]:
                        continue              # wrong letter

                    new_seen = seen | {(nr, nc)}   # a new copy
                    stack.append((nr, nc, i+1, new_seen))

    return False

print(exist(board = [["A","B","C","E"],["S","F","C","S"],["A","D","E","E"]], word = "ABCCED"))
print(exist(board = [["A","B","C","E"],["S","F","C","S"],["A","D","E","E"]], word = "SEE"))
print(exist(board = [["A","B","C","E"],["S","F","C","S"],["A","D","E","E"]], word = "ABCB"))
print(exist(board = [["A","B","C","E"],["S","F","E","S"],["A","D","E","E"]], word = "ABCESEEEFS"))