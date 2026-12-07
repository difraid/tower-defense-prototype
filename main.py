import pygame
import grid

pygame.init()
pygame.display.set_caption("I'm thinking")
screen = pygame.display.set_mode((960, 720), pygame.RESIZABLE)
running = True
fullscreen = False
clock = pygame.time.Clock()
needs_resize = True
drawing = False
last_cell = None
textures = {
    "grass": pygame.image.load('images/grass.png').convert(),
    "stone": pygame.image.load('images/stone.jpg').convert(),
    "water": pygame.image.load('images/water.jpg').convert(),
    "forest": pygame.image.load('images/forest.webp').convert()
}
back = grid.Grid(textures)

def handle_drag(pos):
    global last_cell
    result = back.get_cell_from_pixel(*pos)
    if result and result != last_cell:
        row, col = result
        back.toggle_cell(row, col)
        last_cell = result


while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_F11:
                fullscreen = not fullscreen
                if fullscreen:
                    screen = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)
                else:
                    screen = pygame.display.set_mode((800, 600), pygame.RESIZABLE)

        if event.type == pygame.VIDEORESIZE:
            screen = pygame.display.set_mode((event.w, event.h), pygame.RESIZABLE)
            needs_resize = True

        if event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1:
                drawing = True
                last_cell = None
                handle_drag(event.pos)

        elif event.type == pygame.MOUSEBUTTONUP:
            if event.button == 1:
                drawing = False
                last_cell = None

        elif event.type == pygame.MOUSEMOTION:
            if drawing:
                handle_drag(event.pos)

    if not running:
        break

    if needs_resize:
        back.resize(screen)
        needs_resize = False


    back.draw(screen)




    pygame.display.update()
    clock.tick(60)


pygame.quit()