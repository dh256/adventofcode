from enum import StrEnum

class TileType(StrEnum):
    SAFE = '.'
    TRAP = '^'

def next_row(prev_row: str, row_length: int) -> str:
    row: str = ""
    for x in range(row_length):
        left: TileType = prev_row[x-1] if x > 0 else TileType.SAFE
        centre: TileType = prev_row[x] 
        right: TileType = prev_row[x+1] if x < row_length-1 else TileType.SAFE
        if left == TileType.TRAP and centre == TileType.TRAP and right == TileType.SAFE:
            next_tile = TileType.TRAP
        elif right == TileType.TRAP and centre == TileType.TRAP and left == TileType.SAFE:
            next_tile = TileType.TRAP
        elif left == TileType.TRAP and centre == TileType.SAFE and right == TileType.SAFE:
            next_tile = TileType.TRAP
        elif right == TileType.TRAP and centre == TileType.SAFE and left == TileType.SAFE:
            next_tile = TileType.TRAP
        else:
            next_tile = TileType.SAFE
        row += next_tile
    
    return row

def solution(filename: str, rows:int) -> int:
    with open(filename, 'r') as input_file:
        row: str = input_file.readline().strip('\n')

    row_length: int = len(row)
    safe_tiles: int = row.count(TileType.SAFE)
    for curr_row in range(rows-1):
        row = next_row(row, row_length)
        safe_tiles += row.count(TileType.SAFE)  
            
    # count safe tiles
    return safe_tiles



