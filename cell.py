from graphics import Line, Point, Window

class Cell:
    def __init__(self, window: Window=None) -> None:
        self.has_left_wall = True
        self.has_right_wall = True
        self.has_top_wall = True
        self.has_bottom_wall = True
        self.__x1 = -1.0
        self.__x2 = -1.0
        self.__y1 = -1.0
        self.__y2 = -1.0
        self.__win = window
        self.visited = False

    def draw(self, x1: float, y1: float, x2: float, y2:float) -> None:
        if self.__win is None:
            return

        self.__x1 = x1
        self.__y1 = y1
        self.__x2 = x2
        self.__y2 = y2

        start_pt_t = Point(self.__x1, self.__y1)
        end_pt_t = Point(self.__x2, self.__y1)
        line_t = Line(start_pt_t, end_pt_t)
        if self.has_top_wall:
            self.__win.draw_line(line_t, "black")
        else:
            self.__win.draw_line(line_t, "white")
            
        start_pt_b = Point(self.__x1, self.__y2)
        end_pt_b = Point(self.__x2, self.__y2)
        line_b = Line(start_pt_b, end_pt_b)
        if self.has_bottom_wall:
            self.__win.draw_line(line_b, "black")
        else:
            self.__win.draw_line(line_b, "white")

        start_pt_l = Point(self.__x1, self.__y1)
        end_pt_l = Point(self.__x1, self.__y2)
        line_l = Line(start_pt_l, end_pt_l)
        if self.has_left_wall:
            self.__win.draw_line(line_l, "black")
        else:
            self.__win.draw_line(line_l, "white")

        start_pt_r = Point(self.__x2, self.__y1)
        end_pt_r = Point(self.__x2, self.__y2)
        line_r = Line(start_pt_r, end_pt_r)
        if self.has_right_wall:
            self.__win.draw_line(line_r, "black")
        else:
            self.__win.draw_line(line_r, "white")


    def draw_move(self, to_cell: "Cell", undo: bool = False) -> None:
        if self.__win is None:
            return

        c1x = (self.__x1 + self.__x2) / 2
        c1y = (self.__y1 + self.__y2) / 2
        point1 = Point(c1x, c1y)

        c2x = (to_cell.__x1 + to_cell.__x2) / 2
        c2y = (to_cell.__y1 + to_cell.__y2) / 2
        point2 = Point(c2x, c2y)

        line = Line(point1, point2)

        if undo:
            fill_color = "gray"
        else:
            fill_color = "red"
        self.__win.draw_line(line, fill_color)

