import turtle
import random
import time

WIDTH, HEIGHT = 400, 600
CELL_SIZE = 20
BOARD_WIDTH = 10
BOARD_HEIGHT = 20

COLORS = ['white']

SHAPES = [
    [[1, 1, 1, 1]],  # I
    [[1, 1], [1, 1]],  # O
    [[0, 1, 0], [1, 1, 1]],  # T
    [[1, 0, 0], [1, 1, 1]],  # J
    [[0, 0, 1], [1, 1, 1]],  # L
    [[1, 1, 0], [0, 1, 1]],  # S
    [[0, 1, 1], [1, 1, 0]]   # Z
]

class Piece:
    def __init__(self, shape, color):
        self.shape = shape
        self.color = color
        self.x = BOARD_WIDTH // 2 - len(shape[0]) // 2
        self.y = 0

    def rotate(self):
        self.shape = [list(reversed(col)) for col in zip(*self.shape)]

    def get_positions(self):
        positions = []
        for i, row in enumerate(self.shape):
            for j, cell in enumerate(row):
                if cell:
                    positions.append((self.x + j, self.y + i))
        return positions

class Board:
    def __init__(self):
        self.grid = [[0 for _ in range(BOARD_WIDTH)] for _ in range(BOARD_HEIGHT)]
        self.colors = [[None for _ in range(BOARD_WIDTH)] for _ in range(BOARD_HEIGHT)]

    def is_valid_position(self, piece):
        for x, y in piece.get_positions():
            if x < 0 or x >= BOARD_WIDTH or y >= BOARD_HEIGHT or (y >= 0 and self.grid[y][x]):
                return False
        return True

    def place_piece(self, piece):
        for x, y in piece.get_positions():
            if y >= 0:
                self.grid[y][x] = 1
                self.colors[y][x] = piece.color

    def clear_lines(self):
        lines_cleared = 0
        new_grid = []
        new_colors = []
        for i in range(BOARD_HEIGHT):
            if all(self.grid[i]):
                lines_cleared += 1
            else:
                new_grid.append(self.grid[i])
                new_colors.append(self.colors[i])
        for _ in range(lines_cleared):
            new_grid.insert(0, [0] * BOARD_WIDTH)
            new_colors.insert(0, [None] * BOARD_WIDTH)
        self.grid = new_grid
        self.colors = new_colors
        return lines_cleared

class TetrisGame:
    def __init__(self):
        self.screen = turtle.Screen()
        self.screen.setup(WIDTH, HEIGHT)
        self.screen.bgcolor('black')
        self.screen.title('Tetris - Retro Edition')
        self.screen.tracer(0)  # Desactivar animaciones automáticas

        self.pen = turtle.Turtle()
        self.pen.hideturtle()
        self.pen.speed(0)

        self.board = Board()
        self.current_piece = self.new_piece()
        self.score = 0
        self.lines = 0
        self.game_over = False

        self.screen.listen()
        self.screen.onkey(self.move_left, 'Left')
        self.screen.onkey(self.move_right, 'Right')
        self.screen.onkey(self.rotate_piece, 'space')
        self.screen.onkey(self.drop_faster, 'Down')
        self.screen.onkey(self.restart, 'r')

    def new_piece(self):
        shape = random.choice(SHAPES)
        color = random.choice(COLORS)
        return Piece(shape, color)

    def move_left(self):
        if not self.game_over:
            self.current_piece.x -= 1
            if not self.board.is_valid_position(self.current_piece):
                self.current_piece.x += 1

    def move_right(self):
        if not self.game_over:
            self.current_piece.x += 1
            if not self.board.is_valid_position(self.current_piece):
                self.current_piece.x -= 1

    def rotate_piece(self):
        if not self.game_over:
            self.current_piece.rotate()
            if not self.board.is_valid_position(self.current_piece):
                # Deshacer rotación si no es válida
                self.current_piece.rotate()
                self.current_piece.rotate()
                self.current_piece.rotate()

    def drop_faster(self):
        if not self.game_over:
            self.current_piece.y += 1
            if not self.board.is_valid_position(self.current_piece):
                self.current_piece.y -= 1
                self.lock_piece()

    def lock_piece(self):
        self.board.place_piece(self.current_piece)
        lines = self.board.clear_lines()
        self.lines += lines
        self.score += lines * 100
        self.current_piece = self.new_piece()
        if not self.board.is_valid_position(self.current_piece):
            self.game_over = True

    def draw_board(self):
        self.pen.clear()
        for y in range(BOARD_HEIGHT):
            for x in range(BOARD_WIDTH):
                if self.board.grid[y][x]:
                    self.draw_cell(x, y, self.board.colors[y][x])
        for x, y in self.current_piece.get_positions():
            if y >= 0:
                self.draw_cell(x, y, self.current_piece.color)
        self.pen.penup()
        self.pen.goto(-WIDTH//2 + 10, HEIGHT//2 - 30)
        self.pen.pendown()
        self.pen.color('white')
        self.pen.write(f'Score: {self.score}  Lines: {self.lines}', font=('Arial', 16, 'normal'))
        if self.game_over:
            self.pen.penup()
            self.pen.goto(0, 0)
            self.pen.pendown()
            self.pen.write('GAME OVER - Press R to Restart', align='center', font=('Arial', 24, 'normal'))

    def draw_cell(self, x, y, color):
        self.pen.penup()
        self.pen.goto(x * CELL_SIZE - WIDTH//2, HEIGHT//2 - (y + 1) * CELL_SIZE)
        self.pen.pendown()
        self.pen.fillcolor(color)
        self.pen.begin_fill()
        for _ in range(4):
            self.pen.forward(CELL_SIZE)
            self.pen.right(90)
        self.pen.end_fill()

    def restart(self):
        self.board = Board()
        self.current_piece = self.new_piece()
        self.score = 0
        self.lines = 0
        self.game_over = False

    def run(self):
        while True:
            if not self.game_over:
                self.current_piece.y += 1
                if not self.board.is_valid_position(self.current_piece):
                    self.current_piece.y -= 1
                    self.lock_piece()
            self.draw_board()
            self.screen.update()
            time.sleep(0.5)

if __name__ == '__main__':
    game = TetrisGame()
    game.run()