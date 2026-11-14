from IntCode import IntCode

def main():
    input_file: str = "input.txt"
    code: IntCode = IntCode(input_file)
    painted, _ = code.execute(0)
    print(f'Part 1: {painted}')
    
    code: IntCode = IntCode(input_file)
    _, grid = code.execute(1)
    print(f'Part 2: \n{grid}')
    
if __name__ == "__main__":
    main()