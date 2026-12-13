import tkinter as tk
import random
import json
import os
import copy

COLS = 10
ROWS = 45
CELL = 15
WIDTH = COLS * CELL
HEIGHT = ROWS * CELL
SIDE_WIDTH = 220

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

WEIGHTS_FILE = "tetris_ai_weights.json"

# Výchozí váhy - tyhle jsou zhruba to, co používají dobří boti
DEFAULT_WEIGHTS = {
    'aggregate_height': -0.510066,
    'complete_lines': 0.760666,
    'holes': -0.35663,
    'bumpiness': -0.184483,
}

def load_weights():
    if os.path.exists(WEIGHTS_FILE):
        try:
            with open(WEIGHTS_FILE, 'r') as f:
                data = json.load(f)
                print(f"Načteny váhy z {WEIGHTS_FILE}: {data}")
                return data
        except:
            pass
    return copy.deepcopy(DEFAULT_WEIGHTS)

def save_weights(weights, best_score, generation):
    with open(WEIGHTS_FILE, 'w') as f:
        json.dump({"weights": weights, "best_score": best_score, "generation": generation}, f, indent=2)

class TetrisAI:
    def __init__(self, root):
        self.root = root
        self.root.title("Tetris - AI se učí")
        self.root.resizable(False, False)

        self.canvas = tk.Canvas(root, width=WIDTH + SIDE_WIDTH, height=HEIGHT, bg="#111111", highlightthickness=0)
        self.canvas.pack()

        # --- AI UČENÍ ---
        saved = load_weights()
        # load_weights vrací buď dict vah, nebo dict s metadaty - ošetříme obojí
        if "weights" in saved:
            self.weights = saved["weights"]
            self.best_score = saved.get("best_score", 0)
            self.generation = saved.get("generation", 1)
        else:
            self.weights = saved
            self.best_score = 0
            self.generation = 1

        self.generation_scores = []
        self.speed = 1  # ms mezi tahy AI - sniž pro rychlejší učení, zvyš pro sledování
        self.root.bind("s", lambda e: self.toggle_speed())
        self.root.bind("S", lambda e: self.toggle_speed())

        self.reset_game()
        self.draw()
        self.ai_loop()

    def reset_game(self):
        self.board = [[None for _ in range(COLS)] for _ in range(ROWS)]
        self.score = 0
        self.lines = 0
        self.level = 1
        self.game_over = False
        self.bag = []
        self.next_queue = [self.new_piece() for _ in range(3)]
        self.current = self.next_queue.pop(0)
        self.next_queue.append(self.new_piece())
        self.px = COLS // 2 - 1
        self.py = 0
        self.moves_made = 0

    def new_piece(self):
        if not self.bag:
            self.bag = list(SHAPES.keys())
            random.shuffle(self.bag)
        kind = self.bag.pop()
        shape = [row[:] for row in SHAPES[kind]]
        return {'kind': kind, 'shape': shape}

    def valid(self, board, shape, x, y):
        for r, row in enumerate(shape):
            for c, val in enumerate(row):
                if val:
                    bx, by = x + c, y + r
                    if bx < 0 or bx >= COLS or by >= ROWS:
                        return False
                    if by >= 0 and board[by][bx]:
                        return False
        return True

    # ---------- AI MOZEK ----------
    def rotate_shape(self, shape):
        return [list(row) for row in zip(*shape[::-1])]

    def get_all_rotations(self, shape):
        rots = []
        seen = set()
        cur = shape
        for _ in range(4):
            key = tuple(tuple(r) for r in cur)
            if key not in seen:
                seen.add(key)
                rots.append(cur)
            cur = self.rotate_shape(cur)
        return rots

    def evaluate_board(self, board, lines_cleared):
        # Spočítej featury pro ohodnocení desky
        heights = []
        holes = 0
        for x in range(COLS):
            h = 0
            found_block = False
            col_holes = 0
            for y in range(ROWS):
                if board[y][x]:
                    if not found_block:
                        found_block = True
                        h = ROWS - y
                    # jinak je to blok
                elif found_block:
                    col_holes += 1
            heights.append(h)
            holes += col_holes

        aggregate_height = sum(heights)
        bumpiness = sum(abs(heights[i] - heights[i+1]) for i in range(len(heights)-1))

        # Skóre z vah
        score = (
            self.weights['aggregate_height'] * aggregate_height +
            self.weights['complete_lines'] * lines_cleared +
            self.weights['holes'] * holes +
            self.weights['bumpiness'] * bumpiness
        )
        return score

    def simulate_drop(self, board, shape, x):
        # Najdi Y kam kostka spadne
        y = 0
        # Pokud hned nahoře neplatí, je to game over tah
        if not self.valid(board, shape, x, y):
            return None
        while self.valid(board, shape, x, y + 1):
            y += 1
        # Vytvoř kopii desky s položenou kostkou
        new_board = [row[:] for row in board]
        for r, row in enumerate(shape):
            for c, val in enumerate(row):
                if val:
                    by = y + r
                    bx = x + c
                    if by < 0:
                        return None
                    new_board[by][bx] = 1
        # Odstraň plné řádky
        filtered = [row for row in new_board if any(cell is None for cell in row)]
        cleared = ROWS - len(filtered)
        for _ in range(cleared):
            filtered.insert(0, [None for _ in range(COLS)])
        return filtered, cleared

    def choose_best_move(self):
        best_score = -float('inf')
        best_move = None

        rotations = self.get_all_rotations(self.current['shape'])

        for shape in rotations:
            width = len(shape[0])
            for x in range(-1, COLS - width + 2):
                result = self.simulate_drop(self.board, shape, x)
                if result is None:
                    continue
                new_board, cleared = result
                # Bonus za Tetris (4 řádky) - AI se naučí, že se vyplatí
                bonus = 0
                if cleared == 4:
                    bonus = 2.0
                elif cleared > 0:
                    bonus = cleared * 0.5

                eval_score = self.evaluate_board(new_board, cleared) + bonus

                # Malý náhodný šum aby AI občas zkusila něco nového (exploration)
                eval_score += random.uniform(0, 0.01)

                if eval_score > best_score:
                    best_score = eval_score
                    best_move = (shape, x)

        return best_move

    def do_ai_move(self):
        if self.game_over:
            return

        move = self.choose_best_move()
        if move is None:
            self.game_over = True
            self.on_game_over()
            return

        shape, x = move
        self.current['shape'] = shape
        self.px = x
        # Hard drop
        while self.valid(self.board, self.current['shape'], self.px, self.py + 1):
            self.py += 1
        self.lock()
        self.moves_made += 1
        self.draw()

    def lock(self):
        for r, row in enumerate(self.current['shape']):
            for c, val in enumerate(row):
                if val:
                    by = self.py + r
                    bx = self.px + c
                    if by < 0:
                        self.game_over = True
                        self.on_game_over()
                        return
                    self.board[by][bx] = self.current['kind']
        self.clear_lines()
        self.current = self.next_queue.pop(0)
        self.next_queue.append(self.new_piece())
        self.px = COLS // 2 - 1
        self.py = 0
        if not self.valid(self.board, self.current['shape'], self.px, self.py):
            self.game_over = True
            self.on_game_over()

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

    # ---------- UČENÍ ----------
    def on_game_over(self):
        print(f"Generace {self.generation} konec - Skóre: {self.score}, Linie: {self.lines}, Tahy: {self.moves_made}")
        self.generation_scores.append(self.score)

        # Učení: pokud je to nový best, ulož váhy. Jinak je lehce zmutuj.
        if self.score > self.best_score:
            self.best_score = self.score
            save_weights(self.weights, self.best_score, self.generation)
            print(f"  -> NOVÝ BEST! Ukládám váhy.")
        else:
            # Mutace - zkus mírně změnit váhy, ať se AI posouvá
            # Čím víc her za sebou je horších, tím větší mutace
            mutation_rate = 0.08
            for key in self.weights:
                if random.random() < 0.7:  # 70% šance na mutaci každé váhy
                    change = random.uniform(-mutation_rate, mutation_rate)
                    self.weights[key] += change
            # Občas velká mutace pro objevení nových strategií
            if random.random() < 0.1:
                key = random.choice(list(self.weights.keys()))
                self.weights[key] += random.uniform(-0.3, 0.3)
                print(f"  -> Velká mutace na {key}: {self.weights[key]:.4f}")

            # Pokud je posledních 5 her hodně pod best, vrať se k best vahám a mutuj z nich
            if len(self.generation_scores) >= 5:
                recent_avg = sum(self.generation_scores[-5:]) / 5
                if recent_avg < self.best_score * 0.3 and self.best_score > 0:
                    print(f"  -> Vracím se k best vahám, poslední hry byly slabé")
                    if os.path.exists(WEIGHTS_FILE):
                        with open(WEIGHTS_FILE, 'r') as f:
                            data = json.load(f)
                            self.weights = data["weights"].copy()
                            # malá mutace z best
                            for key in self.weights:
                                self.weights[key] += random.uniform(-0.05, 0.05)

        self.generation += 1
        # Krátká pauza aby bylo vidět GAME OVER, pak nová hra
        self.root.after(1500, self.next_generation)

    def next_generation(self):
        self.reset_game()
        self.draw()
        self.ai_loop()

    def ai_loop(self):
        if not self.game_over:
            self.do_ai_move()
            self.root.after(self.speed, self.ai_loop)

    def toggle_speed(self):
        # S = přepíná mezi pomalým sledováním a rychlým tréninkem
        self.speed = 5 if self.speed > 10 else 100
        print(f"Rychlost: {self.speed}ms")

    # ---------- KRESLENÍ (identické s tvou verzí) ----------
    def draw_cell(self, x, y, color, ghost=False):
        x1 = x * CELL
        y1 = y * CELL
        x2 = x1 + CELL
        y2 = y1 + CELL
        fill = color if not ghost else "#2a2a2a"
        outline = "#000000" if not ghost else "#444444"
        self.canvas.create_rectangle(x1+1, y1+1, x2-1, y2-1, fill=fill, outline=outline)
        self.canvas.create_rectangle(x1+4, y1+4, x2-4, y2-4, fill="", outline="white" if not ghost else "", width=1)

    def draw(self):
        self.canvas.delete("all")
        for y in range(ROWS):
            for x in range(COLS):
                if self.board[y][x]:
                    self.draw_cell(x, y, COLORS[self.board[y][x]])

        if not self.game_over:
            for r, row in enumerate(self.current['shape']):
                for c, val in enumerate(row):
                    if val and self.py + r >= 0:
                        self.draw_cell(self.px + c, self.py + r, COLORS[self.current['kind']])

        sx = WIDTH + 10
        self.canvas.create_text(sx + 100, 20, text="AI TETRIS", fill="#00e5ff", font=("Arial", 13, "bold"))
        self.canvas.create_text(sx + 100, 45, text=f"GENERACE: {self.generation}", fill="white", font=("Arial", 11, "bold"))
        self.canvas.create_text(sx + 100, 68, text=f"SKÓRE: {self.score}", fill="#00e5ff", font=("Arial", 14, "bold"))
        self.canvas.create_text(sx + 100, 90, text=f"BEST: {self.best_score}", fill="#ffeb3b", font=("Arial", 11, "bold"))
        self.canvas.create_text(sx + 100, 110, text=f"LINIE: {self.lines}", fill="white", font=("Arial", 10))
        self.canvas.create_text(sx + 100, 128, text=f"TAHY: {self.moves_made}", fill="white", font=("Arial", 10))

        self.canvas.create_text(sx + 100, 165, text="DALŠÍ", fill="white", font=("Arial", 11, "bold"))
        for i, piece in enumerate(self.next_queue[:3]):
            shape = SHAPES[piece['kind']]
            for r, row in enumerate(shape):
                for c, val in enumerate(row):
                    if val:
                        x1 = sx + 60 + c * 18
                        y1 = 180 + i * 55 + r * 18
                        self.canvas.create_rectangle(x1, y1, x1+17, y1+17, fill=COLORS[piece['kind']], outline="black")

        self.canvas.create_text(sx + 100, 360, text="VÁHY AI:", fill="white", font=("Arial", 11, "bold"))
        y_pos = 380
        for k, v in self.weights.items():
            self.canvas.create_text(sx + 100, y_pos, text=f"{k}: {v:.4f}", fill="#aaaaaa", font=("Arial", 9))
            y_pos += 18

        self.canvas.create_text(sx + 100, 470, text="S = rychlost\nAI se učí sama", fill="#aaaaaa", font=("Arial", 9), justify="center")

        if self.game_over:
            self.canvas.create_rectangle(0, HEIGHT//2-40, WIDTH, HEIGHT//2+40, fill="black")
            self.canvas.create_text(WIDTH//2, HEIGHT//2-10, text="GAME OVER", fill="#ff5252", font=("Arial", 24, "bold"))
            self.canvas.create_text(WIDTH//2, HEIGHT//2+18, text=f"Skóre: {self.score} | Učím se...", fill="white", font=("Arial", 12))

if __name__ == "__main__":
    root = tk.Tk()
    game = TetrisAI(root)
    root.mainloop()
