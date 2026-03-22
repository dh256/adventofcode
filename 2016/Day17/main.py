from hashlib import md5
from dataclasses import dataclass
from enum import StrEnum
from collections import deque

class Direction(StrEnum):
    UP = 'U'
    DOWN = 'D'
    LEFT = 'L'
    RIGHT = 'R'

@dataclass
class Point:
    x: int
    y: int
    
    def next(self, direction: Direction) -> Point:
        if direction == 'D':
            return Point(self.x,self.y+1)
        elif direction == 'U':
            return Point(self.x,self.y-1)
        elif direction == 'L':
            return Point(self.x-1,self.y)
        elif direction == 'R':
            return Point(self.x+1,self.y)
        
def valid_move(next_move: str, curr_pos: Point, direction: str) -> bool:
    if next_move not in ['b', 'c', 'd', 'e', 'f']:
        return False
    
    if curr_pos.y == 0 and direction == 'U':
        return False
    
    if curr_pos.x == 0 and direction == 'L':
        return False
    
    if curr_pos.y == 3 and direction == 'D':
        return False
    
    if curr_pos.x == 3 and direction == 'R':
        return False
    
    return True
    
def solution(passcode: str) -> tuple[str, int]:
    paths: list[str] = list()
    q: deque[tuple[Point, str, str]] = deque()
    q.append((Point(0,0),passcode,''))
    while len(q) > 0:    
        curr_pos, passcode, path = q.popleft()
        next_moves: str = md5(passcode.encode()).hexdigest()[0:4]
        for i, direction in enumerate(Direction):
            if valid_move(next_moves[i], curr_pos, direction):
                new_path: str = path + direction
                new_passcode: str = passcode + str(direction)
                new_pos: Point = curr_pos.next(direction)
                if new_pos == Point(3,3):
                    paths.append(new_path)
                    continue
                q.append((new_pos,new_passcode,new_path))
    else:
        return paths[0], max([len(p) for p in paths])

def main():
    passcode: str = 'njfxhljp'
    answer = solution(passcode)
    print(f"Part 1: {answer[0]}")
    print(f"Part 2: {answer[1]}")

if __name__ == "__main__":
    main()
