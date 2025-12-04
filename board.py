import pygame
from cell import Cell
from sudoku_generator import SudokuGenerator, generate_sudoku

class Board:
    def __init__(self, width, height, screen, difficulty):
        self.width = width
        self.height = height
        self.screen = screen
        self.cells = []
        self.selected_cell = None

        # uses the sudokugenerator class to generate a filled board and a puzzle with spaces removed
        self.board, self.solution = generate_sudoku(9, difficulty)

        #saves original puzzle for the reset button
        self.original_puzzle = [row[:] for row in self.board]

        #tracks which values are filled when the board starts so they are not deleted
        self.fixed = [
            [False, False, False, False, False, False, False, False, False],
            [False, False, False, False, False, False, False, False, False],
            [False, False, False, False, False, False, False, False, False],
            [False, False, False, False, False, False, False, False, False],
            [False, False, False, False, False, False, False, False, False],
            [False, False, False, False, False, False, False, False, False],
            [False, False, False, False, False, False, False, False, False],
            [False, False, False, False, False, False, False, False, False],
            [False, False, False, False, False, False, False, False, False]
        ]
        for i in range(9):
            for j in range(9):
                if self.original_puzzle[i][j] != 0:
                    self.fixed[i][j] = True

        cell_size = width // 9
        for i in range(9):
            row = []
            for j in range(9):
                #adds all 81 cells to the board with the value from the generated board
                row.append(Cell(self.board[i][j], i, j, screen))
            self.cells.append(row)

    def draw(self):
        #grid lines
        for i in range(10):
            line_width = 3 if i % 3 == 0 else 1
            pygame.draw.line(self.screen, (0,0,0), (0, i*self.height//9), (self.width, i*self.height//9), line_width)
            pygame.draw.line(self.screen, (0,0,0), (i*self.width//9, 0), (i*self.width//9, self.height), line_width)

        #draws cells
        for row in self.cells:
            for cell in row:
                cell.draw()

    def select(self, row, col):
        #deselects the old cell
        if self.selected_cell is not None:
            self.selected_cell.selected = False
        self.selected_cell = self.cells[row][col]
        self.selected_cell.selected = True

    def click(self, x, y):
        if  x < self.width and x>=0 and y < self.height and y>=0:
            row = y // (self.height // 9)
            col = x // (self.width // 9)
            return (row, col)
        return None

    def clear(self):
        if not self.selected_cell:
            return
        row = self.selected_cell.row
        column= self.selected_cell.col
        if not self.fixed[row][column]:
            self.selected_cell.set_cell_value(0)
            self.selected_cell.set_sketched_value(0)

    def sketch(self, value):
        if not self.selected_cell:
            return
        row = self.selected_cell.row
        column = self.selected_cell.col
        if not self.fixed[row][column]:
            self.selected_cell.set_sketched_value(value)

    def place_number(self, value):
        if not self.selected_cell:
            return
        row= self.selected_cell.row
        column= self.selected_cell.col
        if not self.fixed[row][column]:
            self.selected_cell.set_cell_value(value)
            self.selected_cell.set_sketched_value(0)

    def reset_to_original(self):
        if self.selected_cell:
            self.selected_cell.selected = False
            self.selected_cell = None

        for i in range(9):
            for j in range(9):
                self.cells[i][j].set_cell_value(self.original_puzzle[i][j])
                self.cells[i][j].set_sketched_value(0)
                self.board[i][j] = self.original_puzzle[i][j]

    def is_full(self):
        for row in self.cells:
            for cell in row:
                if cell.value == 0:
                    return False
        return True

    def update_board(self):
        for i in range(9):
            for j in range(9):
                self.board[i][j] = self.cells[i][j].value

    def check_board(self):
        self.update_board()
        return self.board == self.solution



    def move_selection(self, direction):
        #used for arrow key and WASD functionality

        if not self.selected_cell:
            #Defaults to middle if nothing is selected
            self.select(4, 4)
            return

        row = self.selected_cell.row
        column= self.selected_cell.col
        self.selected_cell.selected == False
        if direction == 1 and row > 0:
            self.select(row - 1, column)
        elif direction == 2 and row < 8:
            self.select(row + 1, column)
        elif direction == 3 and column > 0:
            self.select(row, column - 1)
        elif direction == 4 and column < 8:
            self.select(row, column + 1)