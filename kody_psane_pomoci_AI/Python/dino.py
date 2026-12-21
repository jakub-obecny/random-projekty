#!/usr/bin/env python3
"""A small cross-platform DINO game rendered in the terminal."""

from __future__ import annotations

import random
import time

from blessed import Terminal


WIDTH = 52
GROUND_Y = 10
STANDING_TOP = GROUND_Y - 4
DUCKING_TOP = GROUND_Y - 2
DINO_X = 7

STANDING_DINO = ("  _  ", r" / \ ", "  o  ", "/|_| ")
DUCKING_DINO = ("      ", "      ", "  _  ", "/|_| ")


class DinoGame:
    def __init__(self, seed: int | None = None) -> None:
        self.random = random.Random(seed)
        self.reset()

    def reset(self) -> None:
        self.dino_y = float(STANDING_TOP)
        self.jump_velocity = 0.0
        self.ducking = False
        self.obstacles: list[dict[str, float | str]] = []
        self.score = 0.0
        self.speed = 16.0
        self.spawn_distance = 30.0
        self.paused = False
        self.game_over = False

    @property
    def standing(self) -> bool:
        return self.dino_y >= STANDING_TOP - 0.1

    def jump(self) -> None:
        if self.game_over or self.paused:
            return
        if self.standing and not self.ducking:
            self.jump_velocity = -18.0

    def set_duck(self, ducking: bool) -> None:
        if self.game_over or self.paused:
            return
        self.ducking = ducking and self.standing

    def toggle_pause(self) -> None:
        if not self.game_over:
            self.paused = not self.paused

    def spawn_obstacle(self) -> None:
        kind = self.random.choice(("cactus", "cactus", "bird"))
        if kind == "bird":
            self.obstacles.append({"x": float(WIDTH), "kind": "bird", "top": 6.0, "height": 1.0})
        else:
            height = self.random.choice((1.0, 2.0))
            self.obstacles.append(
                {"x": float(WIDTH), "kind": "cactus", "top": float(GROUND_Y - height), "height": height}
            )

    def update(self, dt: float) -> None:
        if self.paused or self.game_over:
            return

        self.score += dt * 10
        self.speed = min(31.0, 16.0 + self.score / 70)
        self.spawn_distance -= self.speed * dt

        if self.spawn_distance <= 0:
            self.spawn_obstacle()
            self.spawn_distance = self.random.uniform(24.0, 43.0)

        if self.jump_velocity != 0 or self.dino_y < STANDING_TOP:
            self.jump_velocity += 44.0 * dt
            self.dino_y += self.jump_velocity * dt
            if self.dino_y >= STANDING_TOP:
                self.dino_y = float(STANDING_TOP)
                self.jump_velocity = 0.0

        for obstacle in self.obstacles:
            obstacle["x"] = float(obstacle["x"]) - self.speed * dt
        self.obstacles = [obstacle for obstacle in self.obstacles if float(obstacle["x"]) > -3]

        dino_top = DUCKING_TOP if self.ducking else int(self.dino_y)
        dino_height = 2 if self.ducking else 4
        dino_left = DINO_X
        dino_right = DINO_X + 4

        for obstacle in self.obstacles:
            obstacle_left = int(float(obstacle["x"]))
            obstacle_right = obstacle_left + (1 if obstacle["kind"] == "bird" else 2)
            obstacle_top = int(float(obstacle["top"]))
            obstacle_height = int(float(obstacle["height"]))
            obstacle_bottom = obstacle_top + obstacle_height - 1

            if (
                dino_right >= obstacle_left
                and dino_left <= obstacle_right
                and dino_top <= obstacle_bottom
                and dino_top + dino_height - 1 >= obstacle_top
            ):
                self.game_over = True
                break

    def frame(self) -> list[str]:
        rows = [" " * WIDTH for _ in range(GROUND_Y + 1)]
        grid = [list(row) for row in rows]

        for x in range(WIDTH):
            grid[GROUND_Y][x] = "_" if (x + int(self.score)) % 3 else " "

        if self.ducking:
            dino = DUCKING_DINO
            dino_top = DUCKING_TOP
        else:
            dino = STANDING_DINO
            dino_top = int(self.dino_y)

        for index, text in enumerate(dino):
            row = dino_top + index
            if 0 <= row < GROUND_Y:
                for col, char in enumerate(text):
                    x = DINO_X + col
                    if 0 <= x < WIDTH:
                        grid[row][x] = char

        for obstacle in self.obstacles:
            x = int(float(obstacle["x"]))
            kind = str(obstacle["kind"])
            top = int(float(obstacle["top"]))
            if kind == "bird":
                sprite = ("<@>",)
            else:
                height = int(float(obstacle["height"]))
                sprite = ("Y Y",) if height == 1 else ("Y Y", "| |")

            for index, text in enumerate(sprite):
                row = top + index
                if 0 <= row < GROUND_Y:
                    for col, char in enumerate(text):
                        if 0 <= x + col < WIDTH:
                            grid[row][x + col] = char

        return ["".join(row).rstrip() for row in grid]


def draw(term: Terminal, game: DinoGame) -> None:
    output = [term.clear]
    frame = game.frame()

    left = max(0, (term.width - WIDTH) // 2)
    top = max(0, (term.height - len(frame) - 2) // 2)

    output.append(term.move_yx(top, left))
    output.append(f"SCORE {int(game.score):05d}  SPEED {game.speed:.1f}")

    for row, text in enumerate(frame):
        output.append(term.move_yx(top + 1 + row, left))
        output.append(text)

    status_row = top + len(frame) + 2
    if game.game_over:
        status = "GAME OVER  -  R: restart  Q: quit"
    elif game.paused:
        status = "PAUSED  -  P: resume  Q: quit"
    else:
        status = "SPACE/UP: jump  DOWN: duck  P: pause  Q: quit"
    output.append(term.move_yx(status_row, left))
    output.append(status)

    print("".join(output), end="", flush=True)


def key_name(key: object) -> str:
    name = getattr(key, "name", None)
    if name:
        return str(name).lower()
    value = str(key)
    return value.lower()


def main() -> None:
    term = Terminal()
    game = DinoGame()

    with term.fullscreen(), term.hidden_cursor(), term.cbreak():
        previous = time.monotonic()
        while True:
            now = time.monotonic()
            dt = min(0.05, now - previous)
            previous = now

            key = term.inkey(timeout=dt)
            name = key_name(key)

            if name in ("q", "\x03"):
                break
            if game.game_over:
                if name in ("r", " "):
                    game.reset()
                    previous = time.monotonic()
                draw(term, game)
                continue
            if name in ("p",):
                game.toggle_pause()
            elif name in (" ", "\n", "k", "up", "key_up"):
                game.jump()
                game.set_duck(False)
            elif name in ("down", "j", "key_down"):
                game.set_duck(True)
            elif name in ("u", "escape"):
                game.set_duck(False)

            game.update(dt)
            draw(term, game)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        pass
