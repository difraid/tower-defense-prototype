import pygame
import config

class Cell:
    def __init__(self, row, col):
        self.row = row
        self.col = col
        self.type = "empty"
        self.tower = None

    def get_texture_name(self):
        if self.type == "empty":
            return "grass"
        elif self.type == "wall":
            return "stone"
        elif self.type == "river":
            return "water"
        elif self.type == "forest":
            return "forest"




class Grid:
    def __init__(self, textures):
        self.cols = config.cell_cols
        self.rows = config.cell_rows
        self.textures = textures
        self.cells = [[Cell(row, col) for col in range(self.cols)]
                      for row in range(self.rows)]

    def resize(self, screen):
        w, h = screen.get_size()
        self.cell_w = w/self.cols
        self.cell_h = h/self.rows
        self.scaled_textures = {}
        for name, texture in self.textures.items():
            self.scaled_textures[name] = pygame.transform.smoothscale(
                texture, (int(self.cell_w) - 1, int(self.cell_h) - 1)
            )


    def draw(self, screen):
        for row in range(self.rows):
            for col in range(self.cols):
                cell = self.cells[row][col]
                x = col * self.cell_w
                y = row * self.cell_h
                texture_name = cell.get_texture_name()
                background = self.scaled_textures[texture_name]

                pygame.draw.rect(screen, 'grey', (x, y, self.cell_w, self.cell_h), width=1)
                screen.blit(background, (x, y))

    def toggle_cell(self, row, col):
        cell = self.cells[row][col]
        if cell.type == "empty":
            cell.type = "wall"
        elif cell.type == "wall":
            cell.type = "river"
        elif cell.type == "river":
            cell.type = "forest"
        elif cell.type == "forest":
            cell.type = "empty"


    def get_cell_from_pixel(self, x, y):
        col = int(x/self.cell_w)
        row = int(y/self.cell_h)
        if (x % self.cell_w == 0) or (y % self.cell_h == 0):
            return None
        return (row, col)



