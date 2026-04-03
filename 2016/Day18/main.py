from day18 import solution

def main():
    filename: str = 'input.txt'
    rows: int = 40
    print(f'Part 1: {solution(filename,rows)}')
    
    rows: int = 400000
    print(f'Part 2: {solution(filename,rows)}')

if __name__ == "__main__":
    main()