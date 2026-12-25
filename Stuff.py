import numpy as np
import pygame as py
import random

py.init()

cell_size = 5
cell_offset_x = 0
cell_offset_y = 0
scale = 1

while True:
    width = input("input width please: ")
    height = input("input height please: ")

    try:
        width, height = int(width), int(height)
    except ValueError:
        print("Please re-type your values\n")
    else:
        break

while True:
    choice = input("\nrandom or blank: ")

    if choice.lower() == "random":
        life_grid = np.random.randint(
            0, 
            2, 
            (width, height), 
            dtype=np.uint8
        )
        break

    elif choice.lower() == "blank":
        life_grid = np.zeros((width, height), np.uint8)
        break

    else:
        print("Please put in an excepted value")

bipole = np.array([
    [1, 1, 0, 1, 1],
    [1, 0, 1, 0, 1],
    [0, 0, 0, 0, 0],
    [1, 0, 1, 0, 1],
    [1, 1, 0, 1, 1]
], dtype=np.uint8)

puffer_train = np.array([
    [1, 0, 0, 1, 0],
    [0, 0, 0, 0, 1],
    [1, 0, 0, 0, 1],
    [0, 1, 1, 1, 1],
    [0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0],
    [0, 0, 1, 0, 1],
    [0, 1, 1, 1, 0],
    [0, 0, 0, 1, 0],
    [0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0],
    [0, 1, 1, 1, 1],
    [1, 0, 0, 0, 1],
    [0, 0, 0, 0, 1],
    [1, 0, 0, 1, 0]
])

mutation_grid = np.zeros((width, height), np.uint16)

def grid_update(grid, mut_grid):

    near_cells = (
        np.roll(grid, 1, axis=0) +
        np.roll(grid, -1, axis=0) +
        np.roll(grid, 1, axis=1) +
        np.roll(grid, -1, axis=1) +
        np.roll(np.roll(grid, 1, axis=0), 1, axis=1) +
        np.roll(np.roll(grid, 1, axis=0), -1, axis=1) +
        np.roll(np.roll(grid, -1, axis=0), 1, axis=1) +
        np.roll(np.roll(grid, -1, axis=0), -1, axis=1)
    )

    alive = ((near_cells == 3) | ((grid == 1) & (near_cells == 2))).astype(np.uint8)

    for x in range(width):
        for y in range(height):
            if alive[x, y]:
                mut_grid[x,y] = random.randint(0, 2)

    return alive, mut_grid
        
screen = py.display.set_mode((1920, 1080))
py.display.set_caption("My Pygame Window")

def draw_bordered_rect(surface, fill_color, empty_color, cell_value, border_color, rect, border_width=1, radius=0):
    if cell_value >= 1:
        py.draw.rect(surface, fill_color, rect)

    elif cell_value == 0:
        py.draw.rect(surface, empty_color, rect)

    py.draw.rect(surface, border_color, rect, border_width, border_radius=radius)


# 3. Main game loop
clock = py.time.Clock()
running = paused = True
new_life_grid = life_grid

while running:
    for event in py.event.get():
        if event.type == py.QUIT:
            running = False

        if event.type == py.KEYDOWN:
            if event.key ==  py.K_SPACE:
                paused = not paused

        if event.type == py.MOUSEMOTION or event.type == py.MOUSEBUTTONDOWN:

            mouse_x, mouse_y = py.mouse.get_pos()

            grid_x = int((mouse_x + cell_offset_x) // (cell_size * scale))
            grid_y = int((mouse_y + cell_offset_y) // (cell_size * scale))

            in_bounds = (
                0 <= grid_x < new_life_grid.shape[0]
                and 0 <= grid_y < new_life_grid.shape[1]
            )

            if in_bounds:
                if py.mouse.get_pressed()[0]:
                    new_life_grid[int(grid_x), int(grid_y)] = 1

                if py.mouse.get_pressed()[2]:
                    new_life_grid[int(grid_x), int(grid_y)] = 0

        if event.type == py.MOUSEWHEEL:
            if event.y > 0:
                scale *= 1.15
            elif event.y < 0:
                scale /= 1.15

    keys = py.key.get_pressed()

    if keys[py.K_a]:
        cell_offset_x -= 25
    if keys[py.K_d]:
        cell_offset_x += 25
    if keys[py.K_w]: 
        cell_offset_y -= 25
    if keys[py.K_s]: 
        cell_offset_y += 25

    screen.fill((0, 0, 0))

    for x in range(width):
        for y in range(height):
            draw_bordered_rect(screen, 
                               (255,255,255), 
                               (0,0,0), 
                               life_grid[x,y],
                               (0,0,255),
                               (x*(cell_size * scale) - cell_offset_x, 
                                y*(cell_size * scale) - cell_offset_y, 
                                (cell_size * scale), 
                                (cell_size * scale)),
                                )

    if not paused:
        new_life_grid, new_mut_grid = grid_update(life_grid, mutation_grid)

    life_grid = new_life_grid

    py.display.flip()
    clock.tick(10)