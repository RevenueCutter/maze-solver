from graphics import Window
from cell import Cell
import time
import random

class Maze:
    def __init__(
            self,
            x1: int,
            y1: int,
            num_rows: int,
            num_cols: int,
            cell_size_x: float,
            cell_size_y: float,
            win: Window=None,
            seed: int=None,
            ) -> None:
        self.__x1 = x1
        self.__y1 = y1
        self.__num_rows = num_rows
        self.__num_cols = num_cols
        self.__cell_size_x = cell_size_x
        self.__cell_size_y = cell_size_y
        self.__win = win
        if seed is not None:
            random.seed(seed)
        self.__cells = []
        self.__create_cells()
        self.__break_entrance_and_exit()
        self.__break_walls_r(0, 0)
        self.__reset_cells_visited()

    def __create_cells(self) -> None:

        for i in range(self.__num_cols):
            col = []
            for j in range(self.__num_rows):
               cell = Cell(self.__win)
               col.append(cell)
            self.__cells.append(col)

        for i in range(self.__num_cols):
            for j in range(self.__num_rows):
                self.__draw_cell(i, j)

    def __draw_cell(self, i, j) -> None:
        if self.__win is None:
            return

        x1 = self.__x1 + i * self.__cell_size_x
        x2 = x1 + self.__cell_size_x
        y1 = self.__y1 + j * self.__cell_size_y
        y2 = y1 + self.__cell_size_y

        self.__cells[i][j].draw(x1, y1, x2, y2)

        self.__animate()

    def __animate(self) -> None:
        if self.__win is None:
            return

        self.__win.redraw()
        time.sleep(0.05)

    def __break_entrance_and_exit(self):
        self.__cells[0][0].has_top_wall = False
        self.__draw_cell(0, 0)

        self.__cells[self.__num_cols - 1][self.__num_rows - 1].has_bottom_wall = False
        self.__draw_cell(self.__num_cols - 1, self.__num_rows - 1)

    def __break_walls_r(self, i, j):
        self.__cells[i][j].visited = True

        while True:
            to_visit = []
            if j + 1 < self.__num_rows and not self.__cells[i][j + 1].visited:
                to_visit.append((i, j + 1))
            if j - 1 >= 0 and not self.__cells[i][j - 1].visited:
                to_visit.append((i, j - 1))
            if i + 1 < self.__num_cols and not self.__cells[i + 1][j].visited:
                to_visit.append((i + 1, j))
            if i - 1 >= 0 and not self.__cells[i - 1][j].visited:
                to_visit.append((i - 1, j))

            if len(to_visit) == 0:
                self.__draw_cell(i, j)
                return
            else:
                print(f"Cell ({i}, {j}) neighbors: {to_visit}")
                random_index = random.randrange(len(to_visit))
                chosen_neighbor = to_visit[random_index]
                next_i, next_j = chosen_neighbor

                if next_j == j + 1:
                    self.__cells[i][j].has_bottom_wall = False
                    self.__cells[i][next_j].has_top_wall = False
                    self.__draw_cell(i, next_j)

                elif next_j == j - 1:
                    self.__cells[i][j].has_top_wall = False
                    self.__cells[i][next_j].has_bottom_wall = False
                    self.__draw_cell(i, next_j)

                elif next_i == i + 1:
                    self.__cells[i][j].has_right_wall = False
                    self.__cells[next_i][j].has_left_wall = False
                    self.__draw_cell(next_i, j)

                elif next_i == i - 1:
                    self.__cells[i][j].has_left_wall = False
                    self.__cells[next_i][j].has_right_wall = False
                    self.__draw_cell(next_i, j)

                self.__draw_cell(i, j)

                self.__break_walls_r(next_i, next_j)

    def __reset_cells_visited(self):
        for col in self.__cells:
            for cell in col:
                cell.visited = False

    def solve(self) -> bool:
        return self._solve_r(0, 0)

    def _solve_r(self, i: int, j: int) -> bool:
        self.__animate()
        current = self.__cells[i][j]
        current.visited = True

        if i == self.__num_cols - 1 and j == self.__num_rows - 1:
            return True

        if i + 1 < self.__num_cols and not current.has_right_wall and not self.__cells[i + 1][j].visited:
            current.draw_move(self.__cells[i + 1][j])
            if self._solve_r(i + 1, j):
                return True
            else:
                current.draw_move(self.__cells[i + 1][j], True)

        if i - 1 >= 0 and not current.has_left_wall and not self.__cells[i - 1][j].visited:
            current.draw_move(self.__cells[i - 1][j])
            if self._solve_r(i - 1, j):
                return True
            else:
                current.draw_move(self.__cells[i - 1][j], True)

        if j + 1 < self.__num_rows and not current.has_bottom_wall and not self.__cells[i][j + 1].visited:
            current.draw_move(self.__cells[i][j + 1])
            if self._solve_r(i, j + 1):
                return True
            else:
                current.draw_move(self.__cells[i][j + 1], True)

        if j - 1 >= 0 and not current.has_top_wall and not self.__cells[i][j - 1].visited:
            current.draw_move(self.__cells[i][j - 1])
            if self._solve_r(i, j - 1):
                return True
            else:
                current.draw_move(self.__cells[i][j - 1], True)

        return False


