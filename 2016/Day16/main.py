def generate_dragon_curve(initial_state: str, disk_length: int) -> str:
    a: str = initial_state
    while len(a) < disk_length:
        b: str = reversed(a)
        a = f'{a}0{''.join(['0' if c == '1' else '1' for c in b])}'
    return a[0:disk_length]

def checksum(curve: str) -> str:
    checksum: str = curve
    while len(checksum) % 2 == 0:
        next_checksum: str = ''
        for i in range(0,len(checksum),2):
            pair: str = checksum[i:i+2]    
            if pair in ['00','11']:
                next_checksum += '1'
            else:
                next_checksum += '0'
        checksum = next_checksum
    return checksum
        
def solution(initial_state: str, disk_length: int) -> int:
    return checksum(generate_dragon_curve(initial_state, disk_length))

def main():
    initial_state: str = "00111101111101000"
    length: int = 272
    print(f"Part 1: {solution(initial_state, length)}")
    length: int = 35651584
    print(f"Part 2: {solution(initial_state, length)}")

if __name__ == "__main__":
    main()
