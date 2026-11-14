from Point import Point
class Robot:
    directions: list[Point] = [Point(0,1),Point(1,0),Point(0,-1),Point(-1,0)]
    
    def __init__(self):
        self._grid: dict[Point: int] = dict()
        self._curr_pos: Point = Point(0,0)
        self._curr_direction: int = 0
        self._painted_cells: set[Point] = set()
    
    @property
    def painted(self) -> int:
        return len(self._painted_cells)
    
    @property
    def start_colour(self, colour) -> None:
        raise AttributeError("Not readable")
    
    @start_colour.setter
    def start_colour(self, colour: int):
        self._grid[Point(0,0)] = colour
    
    def turn(self,left: bool) -> None:
        if left:
            self._curr_direction = (self._curr_direction - 1) % len(Robot.directions)
        else:
            self._curr_direction = (self._curr_direction + 1) % len(Robot.directions)
    
    def draw_grid(self) -> str:
        xs = [k.x for k in self._grid.keys()]
        ys = [k.y for k in self._grid.keys()]
        start_x = min(xs)
        end_x = max(xs)
        start_y = max(ys)
        end_y = min(ys)
        output_str: str = str()
        for y in range(start_y, end_y-1, -1):
            for x in range(end_x, start_x-1, -1):
                try:
                    colour = self._grid[Point(x,y)]
                except KeyError:
                    colour = 0
                output_str += ' ' if colour == 0 else '#'
            output_str += '\n'
        return output_str
    
    def move(self) -> None:
        self._curr_pos = self._curr_pos + Robot.directions[self._curr_direction]
    
    def move_and_paint(self,colour: int, turn_direction: int):
        self._grid[self._curr_pos] = colour
        self._painted_cells.add(self._curr_pos)
        self.turn(turn_direction)
        self.move()
        try:
            next_input: int = self._grid[self._curr_pos]
        except KeyError:
            next_input = 0
        return next_input