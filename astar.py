import math


grid = [
    "S..#..",
    "#.##..",
    "..#.#.",
    ".#.#.#",
    "....#F"
]
def get_cell(grid, val):
    result = []
    for i, row in enumerate(grid):
        for j, cell in enumerate(row):
            if cell == val:
                result.append((i, j))
    return result

class Point:
    def __init__(self, row, col, grid):
        self.row = row
        self.col = col
        self.grid = grid
        self.f = 0

    def __eq__(self, other):
        return self.row == other.row and self.col == other.col

    def __hash__(self):
        return hash((self.row, self.col))

    def __repr__(self):
        return f"Point({self.row}, {self.col})"

    def get_neighbors(self):
        neighbors = []
        width = len(self.grid[0])
        height = len(self.grid)
        if self.row>0:
            neighbors.append(Point(self.row-1, self.col, self.grid))
        if self.col>0:
            neighbors.append(Point(self.row, self.col, self.grid))
        if self.row<height-1:
            neighbors.append(Point(self.row+1, self.col, self.grid))
        if self.col<width-1:
            neighbors.append(Point(self.row, self.col+1, self.grid))
        if self.row>0 and self.col>0:
            neighbors.append(Point(self.row-1, self.col-1, self.grid))
        if self.row>0 and self.col<width-1:
            neighbors.append(Point(self.row-1, self.col+1, self.grid))
        if self.row<height-1 and self.col>0:
            neighbors.append(Point(self.row+1, self.col-1, self.grid))
        if self.row<height-1 and self.col<width-1:
            neighbors.append(Point(self.row+1, self.col+1, self.grid))
        return neighbors

    def get_h(self, finish):
        return math.sqrt((finish.row - self.row)**2 + (finish.col - self.col)**2)

    def is_obstacle(self):
        return self.grid[self.row][self.col] == "#"

start = Point(*get_cell(grid, "S")[0], grid)
finish = Point(*get_cell(grid, "F")[0], grid)

def astar(start, finish):
    openset = [start]
    closeset = set()
    came_from = {}
    g = {start: 0}
    while openset:
        current = min(openset, key=lambda p: p.f)
        if current == finish:
            path = [current]
            while current in came_from:
                current = came_from[current]
                path.append(current)
            return path[::-1]
        openset.remove(current)
        closeset.add(current)

        for neighbor in current.get_neighbors():
            if neighbor.is_obstacle() or neighbor in closeset:
                continue
            if ((neighbor.row == current.row+1 and neighbor.col == current.col)
            or (neighbor.row == current.row - 1 and neighbor.col == current.col)
            or (neighbor.row == current.row and neighbor.col == current.col + 1)
            or (neighbor.row == current.row and neighbor.col == current.col - 1)):
                new_g = g[current] + 1            # 1 - стоимость пути в соседнюю клетку
            else:
                new_g = g[current] + 1.4
            if neighbor not in g or new_g < g.get(neighbor, float('inf')):
                came_from[neighbor] = current
                g[neighbor] = new_g
                neighbor.f = new_g + neighbor.get_h(finish)
                if neighbor not in openset:
                    openset.append(neighbor)
    return "path don't exist"


p = Point(0, 0, grid)
print(astar(start, finish))

