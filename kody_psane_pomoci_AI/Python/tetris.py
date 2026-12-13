import tkinter as tk
import random

COLS = 10
ROWS = 20
CELL = 30
WIDTH = COLS * CELL
HEIGHT = ROWS * CELL
SIDE_WIDTH = 160

SHAPES = {
    'I': [[1,1,1,1]],
    'O': [[1,1],[1,1]],
    'T': [[0,1,0],[1,1,1]],
    'S': [[0,1,1],[1,1,0]],
    'Z': [[1,1,0],[0,1,1]],
    'J': [[1,0,0],[1,1,1]],
    'L': [[0,0,1],[1,1,1]],
}

COLORS = {
    'I': '#00e5ff',
    'O': '#ffeb3b',
    'T': '#c86bff',
    'S': '#00e676',
    'Z': '#ff5252',
    'J': '#448aff',
    'L': '#ffab40',
}

class Tetris:
    def __init__(self, root):
        self.root = root
        self.root.title("Tetris")
        self.root.resizable(False, False)

        self.canvas = tk.Canvas(root, width=WIDTH + SIDE_WIDTH, height=HEIGHT, bg="#111111", highlightthickness=0)
        self.canvas.pack()

        self.board = [[None for _ in range(COLS)] for _ in range(ROWS)]
        self.score = 0
        self.lines = 0
        self.level = 1
        self.game_over = False
        self.paused = False
        self.hold = None
        self.can_hold = True

        self.bag = []
        self.next_queue = [self.new_piece() for _ in range(3)]
        self.current = self.next_queue.pop(0)
        self.next_queue.append(self.new_piece())
        self.px = COLS // 2 - 1
        self.py = 0

        self.root.bind("<Left>", lambda e: self.move(-1))
        self.root.bind("<Right>", lambda e: self.move(1))
        self.root.bind("<Down>", lambda e: self.soft_drop())
        self.root.bind("<Up>", lambda e: self.rotate())
        self.root.bind("x", lambda e: self.rotate())
        self.root.bind("<space>", lambda e: self.hard_drop())
        self.root.bind("c", lambda e: self.do_hold())
        self.root.bind("C", lambda e: self.do_hold())
        self.root.bind("p", lambda e: self.toggle_pause())
        self.root.bind("P", lambda e: self.toggle_pause())

        self.draw()
        self.tick()

    def new_piece(self):
        if not self.bag:
            self.bag = list(SHAPES.keys())
            random.shuffle(self.bag)
        kind = self.bag.pop()
        shape = [row[:] for row in SHAPES[kind]]
        return {'kind': kind, 'shape': shape}

    def valid(self, shape, x, y):
        for r, row in enumerate(shape):
            for c, val in enumerate(row):
                if val:
                    bx, by = x + c, y + r
                    if bx < 0 or bx >= COLS or by >= ROWS:
                        return False
                    if by >= 0 and self.board[by][bx]:
                        return False
        return True

    def rotate(self):
        if self.game_over or self.paused:
            return
        rotated = [list(row) for row in zip(*self.current['shape'][::-1])]
        # wall kick - zkus posunout
        for dx in [0, -1, 1, -2, 2]:
            if self.valid(rotated, self.px + dx, self.py):
                self.current['shape'] = rotated
                self.px += dx
                break
        self.draw()

    def move(self, dx):
        if self.game_over or self.paused:
            return
        if self.valid(self.current['shape'], self.px + dx, self.py):
            self.px += dx
            self.draw()

    def soft_drop(self):
        if self.game_over or self.paused:
            return
        if self.valid(self.current['shape'], self.px, self.py + 1):
            self.py += 1
            self.score += 1
        else:
            self.lock()
        self.draw()

    def hard_drop(self):
        if self.game_over or self.paused:
            return
        while self.valid(self.current['shape'], self.px, self.py + 1):
            self.py += 1
            self.score += 2
        self.lock()
        self.draw()

    def do_hold(self):
        if self.game_over or self.paused or not self.can_hold:
            return
        if self.hold is None:
            self.hold = self.current
            self.current = self.next_queue.pop(0)
            self.next_queue.append(self.new_piece())
        else:
            self.hold, self.current = self.current, self.hold
        self.hold['shape'] = [row[:] for row in SHAPES[self.hold['kind']]]
        self.px = COLS // 2 - 1
        self.py = 0
        self.can_hold = False
        self.draw()

    def lock(self):
        for r, row in enumerate(self.current['shape']):
            for c, val in enumerate(row):
                if val:
                    by = self.py + r
                    bx = self.px + c
                    if by < 0:
                        self.game_over = True
                        self.draw()
                        return
                    self.board[by][bx] = self.current['kind']
        self.clear_lines()
        self.current = self.next_queue.pop(0)
        self.next_queue.append(self.new_piece())
        self.px = COLS // 2 - 1
        self.py = 0
        self.can_hold = True
        if not self.valid(self.current['shape'], self.px, self.py):
            self.game_over = True

    def clear_lines(self):
        new_board = [row for row in self.board if any(cell is None for cell in row)]
        cleared = ROWS - len(new_board)
        if cleared:
            self.lines += cleared
            self.score += [0, 100, 300, 500, 800][cleared] * self.level
            self.level = self.lines // 10 + 1
            for _ in range(cleared):
                new_board.insert(0, [None for _ in range(COLS)])
            self.board = new_board

    def toggle_pause(self):
        if not self.game_over:
            self.paused = not self.paused
            self.draw()

    def tick(self):
        if not self.game_over and not self.paused:
            if self.valid(self.current['shape'], self.px, self.py + 1):
                self.py += 1
            else:
                self.lock()
            self.draw()
        delay = max(80, 800 - (self.level - 1) * 70)
        self.root.after(delay, self.tick)

    def draw_cell(self, x, y, color, ghost=False):
        x1 = x * CELL
        y1 = y * CELL
        x2 = x1 + CELL
        y2 = y1 + CELL
        fill = color if not ghost else "#2a2a2a"
        outline = "#000000" if not ghost else "#444444"
        self.canvas.create_rectangle(x1+1, y1+1, x2-1, y2-1, fill=fill, outline=outline)
        # lesk
        self.canvas.create_rectangle(x1+4, y1+4, x2-4, y2-4, fill="", outline="white" if not ghost else "", width=1)

    def draw(self):
        self.canvas.delete("all")
        # mřížka
        for y in range(ROWS):
            for x in range(COLS):
                if self.board[y][x]:
                    self.draw_cell(x, y, COLORS[self.board[y][x]])

        # ghost
        if not self.game_over:
            gy = self.py
            while self.valid(self.current['shape'], self.px, gy + 1):
                gy += 1
            for r, row in enumerate(self.current['shape']):
                for c, val in enumerate(row):
                    if val and gy + r >= 0:
                        self.draw_cell(self.px + c, gy + r, "", ghost=True)

            # aktuální kostka
            for r, row in enumerate(self.current['shape']):
                for c, val in enumerate(row):
                    if val and self.py + r >= 0:
                        self.draw_cell(self.px + c, self.py + r, COLORS[self.current['kind']])

        # boční panel
        sx = WIDTH + 10
        self.canvas.create_text(sx + 70, 20, text="SKÓRE", fill="white", font=("Arial", 11, "bold"))
        self.canvas.create_text(sx + 70, 42, text=str(self.score), fill="#00e5ff", font=("Arial", 16, "bold"))
        self.canvas.create_text(sx + 70, 75, text=f"LINIE: {self.lines}", fill="white", font=("Arial", 10))
        self.canvas.create_text(sx + 70, 95, text=f"LEVEL: {self.level}", fill="white", font=("Arial", 10))

        self.canvas.create_text(sx + 70, 130, text="DALŠÍ", fill="white", font=("Arial", 11, "bold"))
        for i, piece in enumerate(self.next_queue[:3]):
            shape = SHAPES[piece['kind']]
            for r, row in enumerate(shape):
                for c, val in enumerate(row):
                    if val:
                        x1 = sx + 40 + c * 18
                        y1 = 145 + i * 55 + r * 18
                        self.canvas.create_rectangle(x1, y1, x1+17, y1+17, fill=COLORS[piece['kind']], outline="black")

        self.canvas.create_text(sx + 70, 330, text="HOLD (C)", fill="white", font=("Arial", 11, "bold"))
        if self.hold:
            shape = SHAPES[self.hold['kind']]
            for r, row in enumerate(shape):
                for c, val in enumerate(row):
                    if val:
                        x1 = sx + 40 + c * 18
                        y1 = 345 + r * 18
                        self.canvas.create_rectangle(x1, y1, x1+17, y1+17, fill=COLORS[self.hold['kind']], outline="black")

        self.canvas.create_text(sx + 70, 470, text="← → pohyb\n↓ dolů\n↑ / X otočit\nmezerník drop\nC hold\nP pauza", fill="#aaaaaa", font=("Arial", 9), justify="center")

        if self.paused:
            self.canvas.create_rectangle(0, HEIGHT//2-30, WIDTH, HEIGHT//2+30, fill="black")
            self.canvas.create_text(WIDTH//2, HEIGHT//2, text="PAUZA", fill="white", font=("Arial", 24, "bold"))
        if self.game_over:
            self.canvas.create_rectangle(0, HEIGHT//2-40, WIDTH, HEIGHT//2+40, fill="black")
            self.canvas.create_text(WIDTH//2, HEIGHT//2-10, text="GAME OVER", fill="#ff5252", font=("Arial", 24, "bold"))
            self.canvas.create_text(WIDTH//2, HEIGHT//2+18, text=f"Skóre: {self.score}", fill="white", font=("Arial", 12))

if __name__ == "__main__":
    root = tk.Tk()
    game = Tetris(root)
    root.mainloop()