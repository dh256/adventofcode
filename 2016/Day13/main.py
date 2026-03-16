from dataclasses import dataclass
from collections import deque

@dataclass
class Point:
    x: int
    y: int
    
    def __add__(self,p:Point) -> Point:
        return Point(self.x + p.x, self.y + p.y)
    
    def neighbours(self) -> list[Point]:
        offsets: list[Point] = [Point(1,0),Point(-1,0),Point(0,1),Point(0,-1)]
        if self.x == 0:
            offsets.remove(Point(-1,0))
        
        if self.y == 0:
            offsets.remove(Point(0,-1))
            
        return [self + p for p in offsets]

    def __hash__(self):
        return hash((self.x, self.y))
    
    def __eq__(self, p: Point) -> bool:
        return self.x == p.x and self.y == p.y

def part1(fav_num: int, destination: Point) -> int:
    # shortest path
    # Do a BFS
    visited_points: set[Point] = set()
    grid: dict[Point, str] = dict()
    q: deque[tuple[Point,int]] = deque()
    q.append((Point(1,1),0))
    while True:
        # get next item on q and get curr_point and distance to this point
        next = q.popleft()
        curr_point: Point = next[0]
        distance: int = next[1]
        
        # add to point to visited_points     
        visited_points.add(curr_point)
        
        # if at destination - done, return distance
        if curr_point == destination:
            return distance
        
        # get possible neighbours
        # for each one, if not already in grid, calculate if wall or space
        for next_point in curr_point.neighbours():
            if not next_point in grid.keys():
                # calculate
                x: int = next_point.x
                y: int = next_point.y
                binary: str = format((x*x + 3*x + 2*x*y + y + y*y) + fav_num, 'b')
                if len([c for c in binary if c == '1']) % 2 == 0:
                    grid[next_point] = '.'
                else:
                    grid[next_point] = '#'
            
            # if point is a space and not visited append to q    
            if grid[next_point] == '.' and next_point not in visited_points:
                q.append((next_point,distance+1))

def part2(fav_num: int) -> int:
    # Do a BFS
    visited_points: set[Point] = set()
    grid: dict[Point, str] = dict()
    q: deque[tuple[Point,int]] = deque()
    q.append((Point(1,1),0))
    while len(q) > 0:
        # get next item on q and get curr_point and distance to this point
        next = q.popleft()
        curr_point: Point = next[0]
        distance: int = next[1]
        
        # add to point to visited_points     
        visited_points.add(curr_point)
        
        # if taken 50 steps do not got any further
        if distance == 50:
            continue
        
        # get possible neighbours
        # for each one, if not already in grid, calculate if wall or space
        for next_point in curr_point.neighbours():
            if not next_point in grid.keys():
                # calculate
                x: int = next_point.x
                y: int = next_point.y
                binary: str = format((x*x + 3*x + 2*x*y + y + y*y) + fav_num, 'b')
                if len([c for c in binary if c == '1']) % 2 == 0:
                    grid[next_point] = '.'
                else:
                    grid[next_point] = '#'
            
            # if point is a space and not visited append to q    
            if grid[next_point] == '.' and next_point not in visited_points:
                q.append((next_point,distance+1))
    
    return len(visited_points)

def main():
    fav_num: int = 1352 #10
    destination: Point = Point(31,39) # Point(7,4) 
    print(f"Part 1: {part1(fav_num, destination)}")
    print(f"Part 2: {part2(fav_num)}")

if __name__ == "__main__":
    main()
