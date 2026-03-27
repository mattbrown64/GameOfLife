import pygame
import sys
from game import Game

WINDOW_TITLE = 'Game of Life - Cursor Editor'
CELL_SIZE = 20
FPS = 30


def draw_grid(screen, game_obj, cursor):
    width = game_obj.grid.width
    height = game_obj.grid.height

    for y in range(height):
        for x in range(width):
            c = game_obj.grid.get_cell(x, y)
            color = c.get_color() if c.is_alive() else (0, 0, 0)
            rect = pygame.Rect(x * CELL_SIZE, y * CELL_SIZE, CELL_SIZE, CELL_SIZE)
            pygame.draw.rect(screen, color, rect)
            pygame.draw.rect(screen, (40, 40, 40), rect, 1)

    # draw cursor highlight
    cx, cy = cursor
    rect = pygame.Rect(cx * CELL_SIZE, cy * CELL_SIZE, CELL_SIZE, CELL_SIZE)
    pygame.draw.rect(screen, (255, 255, 255), rect, 2)


def main():
    pygame.init()

    g = Game('Conway', width=40, height=30)

    screen_width = g.grid.width * CELL_SIZE
    screen_height = g.grid.height * CELL_SIZE + 200  # add bottom area for text

    screen = pygame.display.set_mode((screen_width, screen_height))
    pygame.display.set_caption(WINDOW_TITLE)
    clock = pygame.time.Clock()

    cursor = [0, 0]
    running = False

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    pygame.quit()
                    sys.exit()
                elif event.key == pygame.K_UP:
                    cursor[1] = (cursor[1] - 1) % g.grid.height
                elif event.key == pygame.K_DOWN:
                    cursor[1] = (cursor[1] + 1) % g.grid.height
                elif event.key == pygame.K_LEFT:
                    cursor[0] = (cursor[0] - 1) % g.grid.width
                elif event.key == pygame.K_RIGHT:
                    cursor[0] = (cursor[0] + 1) % g.grid.width
                elif event.key == pygame.K_SPACE:
                    running = not running
                elif event.key == pygame.K_RETURN:
                    # Keep ENTER action for an optional single-step while stopped
                    if not running:
                        g.tick()
                elif event.key == pygame.K_r:
                    cell = g.grid.get_cell(cursor[0], cursor[1])
                    if cell is not None:
                        if cell.get_color()[0] > 0:
                            cell.remove_color('red')
                        else:
                            cell.add_color('red')
                elif event.key == pygame.K_g:
                    cell = g.grid.get_cell(cursor[0], cursor[1])
                    if cell is not None:
                        if cell.get_color()[1] > 0:
                            cell.remove_color('green')
                        else:
                            cell.add_color('green')
                elif event.key == pygame.K_b:
                    cell = g.grid.get_cell(cursor[0], cursor[1])
                    if cell is not None:
                        if cell.get_color()[2] > 0:
                            cell.remove_color('blue')
                        else:
                            cell.add_color('blue')
                elif event.key == pygame.K_x:
                    cell = g.grid.get_cell(cursor[0], cursor[1])
                    if cell is not None:
                        cell.remove_color('red')
                        cell.remove_color('green')
                        cell.remove_color('blue')
                elif event.key == pygame.K_s:
                    g.tick()
                elif event.key == pygame.K_c:
                    # clear grid
                    for y in range(g.grid.height):
                        for x in range(g.grid.width):
                            cell = g.grid.get_cell(x, y)
                            if cell is not None:
                                cell.set_alive(False)

            # clicks no longer toggle cells (disabled per request)
            elif event.type == pygame.MOUSEBUTTONDOWN:
                mx, my = event.pos
                x = mx // CELL_SIZE
                y = my // CELL_SIZE
                if 0 <= x < g.grid.width and 0 <= y < g.grid.height:
                    cursor = [x, y]
        if running:
            g.tick()

        screen.fill((0, 0, 0))
        draw_grid(screen, g, cursor)

        # draw the bottom info background
        info_rect = pygame.Rect(0, g.grid.height * CELL_SIZE, screen_width, screen_height - g.grid.height * CELL_SIZE)
        pygame.draw.rect(screen, (255, 255, 255), info_rect)

        font = pygame.font.SysFont('Arial', 16)

        # draw running/stopped icon
        icon_color = (0, 200, 0) if running else (200, 0, 0)
        pygame.draw.circle(screen, icon_color, (20, g.grid.height * CELL_SIZE + 20), 8)
        label = 'RUNNING' if running else 'STOPPED'
        label_surf = font.render(label, True, (0, 0, 0))
        screen.blit(label_surf, (35, g.grid.height * CELL_SIZE + 11))

        text_y_start = g.grid.height * CELL_SIZE + 35
        lines = [
            'Arrow keys: move cursor',
            'SPACE: start/stop simulation',
            'ENTER: single step when stopped',
            'R/G/B: add/remove red/green/blue to selected cell',
            'X: clear selected cell color',
            'S: step simulation once',
            'C: clear grid',
            'ESC: exit',
            'Click: move cursor only',
        ]

        for i, text in enumerate(lines):
            surf = font.render(text, True, (0, 0, 0))
            screen.blit(surf, (5, text_y_start + i * 18))

        pygame.display.flip()
        clock.tick(FPS)


if __name__ == '__main__':
    main()