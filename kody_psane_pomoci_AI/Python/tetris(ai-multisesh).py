import os
import sys
import json
import random
import time
import copy
import multiprocessing as mp
from multiprocessing import Manager

# ============ KONFIGURACE ============
WEIGHTS_FILE = "best_weights_multicore.json"
STATS_FILE = "training_stats.json"
NUM_WORKERS = os.cpu_count()  # použij všechna jádra
# Pokud chceš nechat 1 jádro na systém, dej: NUM_WORKERS = max(1, os.cpu_count() - 1)

COLS = 10
ROWS = 20

SHAPES = {
    'I': [[1,1,1,1]],
    'O': [[1,1],[1,1]],
    'T': [[0,1,0],[1,1,1]],
    'S': [[0,1,1],[1,1,0]],
    'Z': [[1,1,0],[0,1,1]],
    'J': [[1,0,0],[1,1,1]],
    'L': [[0,0,1],[1,1,1]],
}

DEFAULT_WEIGHTS = {
    'aggregate_height': -0.510066,
    'complete_lines': 0.760666,
    'holes': -0.35663,
    'bumpiness': -0.184483,
}

COLORS = {
    'I': '#00e5ff',
    'O': '#ffeb3b',
    'T': '#c86bff',
    'S': '#00e676',
    'Z': '#ff5252',
    'J': '#448aff',
    'L': '#ffab40',
    1: '#aaaaaa',  # pojistka - kdyby se tam dostala 1 místo druhu kostky
}

# ============ HEADLESS ENGINE (bez grafiky = ultra rychlý) ============
class HeadlessTetris:
    def __init__(self, weights):
        self.weights = weights
        self.reset()

    def reset(self):
        self.board = [[None]*COLS for _ in range(ROWS)]
        self.score = 0
        self.lines = 0
        self.bag = []
        self.next_queue = [self.new_piece() for _ in range(3)]
        self.current = self.next_queue.pop(0)
        self.next_queue.append(self.new_piece())
        self.game_over = False
        self.moves = 0

    def new_piece(self):
        if not self.bag:
            self.bag = list(SHAPES.keys())
            random.shuffle(self.bag)
        kind = self.bag.pop()
        return {'kind': kind, 'shape': [r[:] for r in SHAPES[kind]]}

    def valid(self, board, shape, x, y):
        for r, row in enumerate(shape):
            for c, v in enumerate(row):
                if v:
                    bx, by = x+c, y+r
                    if bx < 0 or bx >= COLS or by >= ROWS:
                        return False
                    if by >= 0 and board[by][bx]:
                        return False
        return True

    def rotate(self, shape):
        return [list(row) for row in zip(*shape[::-1])]

    def get_rotations(self, shape):
        rots, seen = [], set()
        cur = shape
        for _ in range(4):
            k = tuple(tuple(r) for r in cur)
            if k not in seen:
                seen.add(k); rots.append(cur)
            cur = self.rotate(cur)
        return rots

    def evaluate(self, board, cleared):
        heights = []
        holes = 0
        for x in range(COLS):
            h = 0; found = False; col_holes = 0
            for y in range(ROWS):
                if board[y][x]:
                    if not found:
                        found = True; h = ROWS - y
                elif found:
                    col_holes += 1
            heights.append(h); holes += col_holes
        agg = sum(heights)
        bump = sum(abs(heights[i]-heights[i+1]) for i in range(len(heights)-1))
        return (
            self.weights['aggregate_height'] * agg +
            self.weights['complete_lines'] * cleared +
            self.weights['holes'] * holes +
            self.weights['bumpiness'] * bump
        )

    def simulate(self, board, shape, x):
        y = 0
        if not self.valid(board, shape, x, y):
            return None
        while self.valid(board, shape, x, y+1):
            y += 1
        nb = [row[:] for row in board]
        for r, row in enumerate(shape):
            for c, v in enumerate(row):
                if v:
                    if y+r < 0: return None
                    nb[y+r][x+c] = 1  # v simulaci stačí 1, jen na vyhodnocení
        filtered = [row for row in nb if any(c is None for c in row)]
        cleared = ROWS - len(filtered)
        for _ in range(cleared):
            filtered.insert(0, [None]*COLS)
        return filtered, cleared

    def best_move(self):
        best = -float('inf'); best_move = None
        for shape in self.get_rotations(self.current['shape']):
            w = len(shape[0])
            for x in range(-1, COLS - w + 2):
                res = self.simulate(self.board, shape, x)
                if res is None: continue
                nb, cleared = res
                bonus = 2.0 if cleared == 4 else cleared * 0.5
                s = self.evaluate(nb, cleared) + bonus + random.uniform(0, 0.01)
                if s > best:
                    best = s; best_move = (shape, x)
        return best_move

    def step(self):
        if self.game_over: return False
        move = self.best_move()
        if move is None:
            self.game_over = True; return False
        shape, x = move
        # drop
        y = 0
        while self.valid(self.board, shape, x, y+1):
            y += 1
        # OPRAVA: ukládáme kind ('I', 'T', ...), ne 1 - kvůli barvám ve vizualizéru
        kind = self.current['kind']
        for r, row in enumerate(shape):
            for c, v in enumerate(row):
                if v:
                    if y+r < 0:
                        self.game_over = True; return False
                    self.board[y+r][x+c] = kind
        # clear
        nb = [row for row in self.board if any(c is None for c in row)]
        cleared = ROWS - len(nb)
        if cleared:
            self.lines += cleared
            self.score += [0,100,300,500,800][cleared]
            for _ in range(cleared):
                nb.insert(0, [None]*COLS)
            self.board = nb
        self.current = self.next_queue.pop(0)
        self.next_queue.append(self.new_piece())
        self.moves += 1
        if not self.valid(self.board, self.current['shape'], COLS//2-1, 0):
            self.game_over = True
        return not self.game_over

    def play_full_game(self):
        self.reset()
        max_moves = 5000
        while not self.game_over and self.moves < max_moves:
            self.step()
        return self.score, self.lines, self.moves

# ============ WORKER - běží na 1 jádře ============
def worker_loop(worker_id, shared_best, lock, stats_dict):
    random.seed(time.time() + worker_id * 1000 + os.getpid())

    with lock:
        if shared_best['weights'] is None:
            my_weights = copy.deepcopy(DEFAULT_WEIGHTS)
            my_best = 0
        else:
            my_weights = copy.deepcopy(shared_best['weights'])
            my_best = shared_best['best_score']

    local_games = 0
    local_best = my_best
    print(f"[Worker {worker_id} | PID {os.getpid()}] START - váhy: {my_weights}", flush=True)

    while True:
        try:
            if local_games % 10 == 0:
                with lock:
                    if shared_best['best_score'] > local_best:
                        print(f"[Worker {worker_id}] 🔥 Přebírám lepší váhy od jiného jádra! Best: {shared_best['best_score']}", flush=True)
                        my_weights = copy.deepcopy(shared_best['weights'])
                        local_best = shared_best['best_score']

            if worker_id == 0:
                mutation = 0.03
            elif worker_id % 3 == 0:
                mutation = 0.25
            else:
                mutation = 0.08

            trial_weights = copy.deepcopy(my_weights)
            for k in trial_weights:
                if random.random() < 0.8:
                    trial_weights[k] += random.uniform(-mutation, mutation)
            if random.random() < 0.05:
                k = random.choice(list(trial_weights.keys()))
                trial_weights[k] += random.uniform(-0.5, 0.5)

            game = HeadlessTetris(trial_weights)
            score, lines, moves = game.play_full_game()
            local_games += 1

            if score > local_best:
                local_best = score
                my_weights = trial_weights
                print(f"[Worker {worker_id}] ✅ Nový local best: {score} (linie {lines}, tahy {moves}) | gen {local_games}", flush=True)

                with lock:
                    if score > shared_best['best_score']:
                        shared_best['best_score'] = score
                        shared_best['weights'] = copy.deepcopy(trial_weights)
                        shared_best['generation'] += 1
                        with open(WEIGHTS_FILE, 'w') as f:
                            json.dump({
                                "weights": trial_weights,
                                "best_score": score,
                                "generation": shared_best['generation'],
                                "worker_id": worker_id,
                                "timestamp": time.time()
                            }, f, indent=2)
                        print(f"[Worker {worker_id}] 🏆 NOVÝ GLOBÁLNÍ BEST: {score} !!! Ukládám, všechna jádra převezmou.", flush=True)

            stats_dict[worker_id] = {
                "games": local_games,
                "best": local_best,
                "last_score": score,
                "weights": my_weights
            }

        except KeyboardInterrupt:
            break
        except Exception as e:
            print(f"[Worker {worker_id}] Error: {e}", flush=True)
            time.sleep(0.1)

# ============ MONITOR ============
def monitor_loop(shared_best, stats_dict):
    start = time.time()
    while True:
        time.sleep(3)
        elapsed = time.time() - start
        total_games = sum(s.get("games", 0) for s in stats_dict.values())
        print(f"\n{'='*70}", flush=True)
        print(f"⏱️  {elapsed:.0f}s | 🎮 Celkem her: {total_games} | 🏆 GLOBÁLNÍ BEST: {shared_best['best_score']} | Gen: {shared_best['generation']}", flush=True)
        print(f"🧠 Best váhy: {shared_best['weights']}", flush=True)
        for wid in sorted(stats_dict.keys()):
            s = stats_dict[wid]
            print(f"  Core {wid}: her {s.get('games',0)} | local best {s.get('best',0)} | poslední {s.get('last_score',0)}", flush=True)
        print(f"{'='*70}\n", flush=True)
        try:
            with open(STATS_FILE, 'w') as f:
                json.dump({
                    "total_games": total_games,
                    "best_score": shared_best['best_score'],
                    "weights": shared_best['weights'],
                    "elapsed": elapsed,
                    "workers": dict(stats_dict)
                }, f, indent=2)
        except: pass

# ============ VIZUÁLNÍ OKNO ============
def visualizer_loop():
    import tkinter as tk
    CELL = 30
    WIDTH = COLS * CELL
    HEIGHT = ROWS * CELL
    SIDE = 220

    root = tk.Tk()
    root.title(f"AI Šampion - sleduje best z {NUM_WORKERS} jader")
    root.resizable(False, False)
    canvas = tk.Canvas(root, width=WIDTH+SIDE, height=HEIGHT, bg="#111111", highlightthickness=0)
    canvas.pack()

    game = None
    current_weights = None

    def load_best_weights():
        try:
            with open(WEIGHTS_FILE, 'r') as f:
                d = json.load(f)
                return d["weights"], d["best_score"]
        except:
            return copy.deepcopy(DEFAULT_WEIGHTS), 0

    def draw():
        canvas.delete("all")
        if game is None: return
        for y in range(ROWS):
            for x in range(COLS):
                if game.board[y][x]:
                    x1, y1 = x*CELL, y*CELL
                    # OPRAVA: .get() místo [] - už nikdy nespadne na KeyError
                    color = COLORS.get(game.board[y][x], '#aaaaaa')
                    canvas.create_rectangle(x1+1, y1+1, x1+CELL-1, y1+CELL-1, fill=color, outline="black")
        sx = WIDTH + 10
        canvas.create_text(sx+100, 30, text="🏆 ŠAMPION", fill="#00e5ff", font=("Arial", 13, "bold"))
        canvas.create_text(sx+100, 60, text=f"SKÓRE: {game.score}", fill="white", font=("Arial", 12, "bold"))
        canvas.create_text(sx+100, 85, text=f"LINIE: {game.lines}", fill="white", font=("Arial", 10))
        canvas.create_text(sx+100, 110, text=f"TAHY: {game.moves}", fill="white", font=("Arial", 10))
        try:
            with open(STATS_FILE, 'r') as f:
                st = json.load(f)
                canvas.create_text(sx+100, 150, text=f"GLOBÁLNÍ BEST:", fill="#ffeb3b", font=("Arial", 11, "bold"))
                canvas.create_text(sx+100, 172, text=str(st.get("best_score",0)), fill="#ffeb3b", font=("Arial", 14, "bold"))
                canvas.create_text(sx+100, 200, text=f"Celkem her: {st.get('total_games',0)}", fill="white", font=("Arial", 10))
                canvas.create_text(sx+100, 220, text=f"Jader: {NUM_WORKERS}", fill="white", font=("Arial", 10))
        except: pass
        canvas.create_text(sx+100, 300, text="VÁHY ŠAMPIONA:", fill="white", font=("Arial", 11, "bold"))
        y = 320
        for k,v in (current_weights or {}).items():
            canvas.create_text(sx+100, y, text=f"{k}: {v:.4f}", fill="#aaaaaa", font=("Arial", 9))
            y += 18
        if game.game_over:
            canvas.create_rectangle(0, HEIGHT//2-30, WIDTH, HEIGHT//2+30, fill="black")
            canvas.create_text(WIDTH//2, HEIGHT//2, text="GAME OVER - nová hra", fill="white", font=("Arial", 16, "bold"))

    def tick():
        nonlocal game, current_weights
        w, best = load_best_weights()
        if current_weights is None or w != current_weights:
            print(f"[Vizualizér] Přepínám na nové best váhy: {w} (best {best})")
            current_weights = w
            game = HeadlessTetris(w)

        if game.game_over:
            game = HeadlessTetris(current_weights)

        for _ in range(2):
            if not game.game_over:
                game.step()
            else:
                break
        draw()
        root.after(50, tick)

    tick()
    root.mainloop()

# ============ MAIN ============
if __name__ == "__main__":
    mp.freeze_support()
    print(f"🚀 Spouštím Tetris AI trénink na {NUM_WORKERS} jádrech!")
    print(f"💻 CPU: {os.cpu_count()} jader detekováno")
    print(f"📁 Váhy se ukládají do: {WEIGHTS_FILE}")
    print("⏹️  Pro zastavení: Ctrl+C\n")

    manager = Manager()
    shared_best = manager.dict()
    if os.path.exists(WEIGHTS_FILE):
        with open(WEIGHTS_FILE, 'r') as f:
            d = json.load(f)
            shared_best['weights'] = d["weights"]
            shared_best['best_score'] = d["best_score"]
            shared_best['generation'] = d.get("generation", 1)
            print(f"📂 Pokračuji z uloženého best: {d['best_score']} - {d['weights']}")
    else:
        shared_best['weights'] = copy.deepcopy(DEFAULT_WEIGHTS)
        shared_best['best_score'] = 0
        shared_best['generation'] = 1

    lock = manager.Lock()
    stats_dict = manager.dict()

    processes = []

    for i in range(NUM_WORKERS):
        p = mp.Process(target=worker_loop, args=(i, shared_best, lock, stats_dict), daemon=True)
        p.start()
        processes.append(p)

    monitor = mp.Process(target=monitor_loop, args=(shared_best, stats_dict), daemon=True)
    monitor.start()
    processes.append(monitor)

    try:
        visualizer_loop()
    except KeyboardInterrupt:
        print("\n🛑 Zastavuji...")
    finally:
        for p in processes:
            p.terminate()
        print(f"✅ Hotovo. Finální best: {shared_best['best_score']}")
        print(f"📁 Váhy uloženy v {WEIGHTS_FILE}")