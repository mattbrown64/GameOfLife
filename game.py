from grid import Grid
import random
from typing import Optional

class Game:
    def __init__(self, name: str, width: int = 20, height: int = 20):
        self.name = name
        self.grid = Grid(width, height)

    def seed_random(self, density: float = 0.25) -> None:
        for y in range(self.grid.height):
            for x in range(self.grid.width):
                if random.random() < density:
                    c = self.grid.get_cell(x, y)
                    if c is not None:
                        c.alive = True
                        c.color = (random.randint(100, 255), random.randint(100, 255), random.randint(100, 255))

    def tick(self) -> None:
        self.grid.tick()

    def display(self) -> None:
        self.grid.display()    