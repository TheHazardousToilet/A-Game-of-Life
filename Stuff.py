import numpy as np
import pygame as py
import random

py.init()

cell_size = 5
cell_offset_x = 0
cell_offset_y = 0
scale = 1

width = int(input("input width please: "))
height = int(input("input height please: "))
choice = input("random or blank: ")

if choice.lower() == "random":
    life_grid = np.random.randint(
        0, 
        2, 
        (width, height), 
        dtype=np.uint8
    )

elif choice.lower() == "blank":
    life_grid = np.zeros((width, height), np.uint8)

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

# 3. Main game loop
clock = py.time.Clock()
running = True
paused = True
new_life_grid = life_grid

while running:
    for event in py.event.get():
        if event.type == py.QUIT:
            running = False

        if event.type == py.MOUSEMOTION or event.type == py.MOUSEBUTTONDOWN:
            if py.mouse.get_pressed()[0]:
                mouse_x, mouse_y = py.mouse.get_pos()

                grid_x = mouse_x // (cell_size * scale) + (cell_offset_x // cell_size)
                grid_y = mouse_y // (cell_size * scale) + (cell_offset_y // cell_size)

                in_bounds = (
                    0 <= grid_x < new_life_grid.shape[0]
                    and 0 <= grid_y < new_life_grid.shape[1]
                )
                
                if in_bounds:
                    new_life_grid[int(grid_x), int(grid_y)] = 1       

            if py.mouse.get_pressed()[2]:
                mouse_x, mouse_y = py.mouse.get_pos()

                grid_x = mouse_x // (cell_size * scale) + (cell_offset_x // cell_size)
                grid_y = mouse_y // (cell_size * scale) + (cell_offset_y // cell_size)
                
                in_bounds = (
                    0 <= grid_x < new_life_grid.shape[0]
                    and 0 <= grid_y < new_life_grid.shape[1]
                )
                
                if in_bounds:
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
    if keys[py.K_SPACE]:
        paused = not paused

    screen.fill((0, 0, 0))

    for x in range(width):
        for y in range(height):
            if life_grid[x,y] == 1:
                py.draw.rect(screen, 
                            (255,255,255), 
                            (x*(cell_size * scale) - cell_offset_x, 
                            y*(cell_size * scale) - cell_offset_y, 
                            (cell_size * scale), 
                            (cell_size * scale)))

    if not paused:
        new_life_grid, new_mut_grid = grid_update(life_grid, mutation_grid)

    life_grid = new_life_grid

    py.display.flip()
    clock.tick(10)