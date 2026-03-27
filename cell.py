import random

class Cell:
    def __init__(self):
       self.alive = False
       self.color = (0, 0, 0)

    def copy(self):
        c = Cell()
        c.alive = self.alive
        c.color = self.color
        return c

    def set_alive(self, alive: bool):
        self.alive = alive
        if not alive:
            self.color = (0, 0, 0)

    def update(self, neighbors):
        """Update the current cell state using a list/array of neighbor Cell objects."""
        live_neighbors = [neighbor for neighbor in neighbors if neighbor.is_alive()]
        live_neighbor_count = len(live_neighbors)

        if self.alive:
            if live_neighbor_count < 2 or live_neighbor_count > 3:
                self.alive = False
                self.color = (0, 0, 0)
            else:
                self.color = self.average_color(live_neighbors)
        else:
            if live_neighbor_count == 3:
                self.alive = True
                self.color = self.average_color(live_neighbors)

    def average_color(self, neighbors, jitter=10):
        if not neighbors:
            return (0, 0, 0)

        r = sum(neighbor.get_color()[0] for neighbor in neighbors) / len(neighbors)
        g = sum(neighbor.get_color()[1] for neighbor in neighbors) / len(neighbors)
        b = sum(neighbor.get_color()[2] for neighbor in neighbors) / len(neighbors)

        r = int(round(r + random.randint(-jitter, jitter)))
        g = int(round(g + random.randint(-jitter, jitter)))
        b = int(round(b + random.randint(-jitter, jitter)))

        return self.clamp_color((r, g, b))

    def clamp_color(self, color):
        r = max(0, min(255, color[0]))
        g = max(0, min(255, color[1]))
        b = max(0, min(255, color[2]))
        return (r, g, b)

    def is_alive(self):
        return self.alive

    def get_color(self):
        return self.color

    def add_color(self, added_color: str):
        self.alive = True
        if added_color == 'red':
            self.color = self.clamp_color((self.color[0] + 255, self.color[1], self.color[2]))
        elif added_color == 'green':
            self.color = self.clamp_color((self.color[0], self.color[1] + 255, self.color[2]))
        elif added_color == 'blue':
            self.color = self.clamp_color((self.color[0], self.color[1], self.color[2] + 255))

    def remove_color(self, removed_color: str):
        if removed_color == 'red':
            self.color = self.clamp_color((self.color[0] - 255, self.color[1], self.color[2]))
        elif removed_color == 'green':
            self.color = self.clamp_color((self.color[0], self.color[1] - 255, self.color[2]))
        elif removed_color == 'blue':
            self.color = self.clamp_color((self.color[0], self.color[1], self.color[2] - 255))

        if self.color == (0, 0, 0):
            self.alive = False
        else:
            self.alive = True
    