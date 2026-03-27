from typing import List, Optional
from cell import Cell

class Grid:
    def __init__(self, width: int, height: int):
        self.width = width
        self.height = height
        self.grid: List[List[Cell]] = [[Cell() for _ in range(width)] for _ in range(height)]

    def set_cell(self, x: int, y: int, value: Cell) -> None:
        if 0 <= x < self.width and 0 <= y < self.height:
            self.grid[y][x] = value

    def get_cell(self, x: int, y: int) -> Optional[Cell]:
        if 0 <= x < self.width and 0 <= y < self.height:
            return self.grid[y][x]
        return None

    def display(self) -> None:
        for row in self.grid:
            print(' '.join('█' if c.is_alive() else '.' for c in row))

    def get_neighbors(self, x: int, y: int) -> List[Optional[Cell]]:
        neighbors = []
        for dy in [-1, 0, 1]:
            for dx in [-1, 0, 1]:
                if dx == 0 and dy == 0:
                    continue
                neighbor_x = (x + dx) % self.width
                neighbor_y = (y + dy) % self.height
                neighbors.append(self.get_cell(neighbor_x, neighbor_y))
        return neighbors

    def tick(self) -> None:
        next_grid = [[self.grid[y][x].copy() for x in range(self.width)] for y in range(self.height)]

        for y in range(self.height):
            for x in range(self.width):
                neighbors = [n for n in self.get_neighbors(x, y) if n is not None]
                next_grid[y][x].update(neighbors)

        self.grid = next_grid
        
