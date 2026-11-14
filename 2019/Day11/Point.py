from dataclasses import dataclass

@dataclass
class Point:
    x: int
    y: int
    
    def __add__(self, p1:Point) -> Point:
        return Point(self.x + p1.x, self.y + p1.y)

    def __eq__(self, p1: Point) -> bool:
        return self.x == p1.x and self.y == p1.y
    
    def __hash__(self) -> int:
        return hash((self.x,self.y))