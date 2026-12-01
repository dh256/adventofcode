from Day1 import Day1

def main() -> None:
    day1 = Day1('input.txt')
    print(f'Part 1: {day1.item_totals(0,3)}')
    print(f'Part 2: {day1.item_totals(-3,None)}')
    
if __name__ == '__main__':
    main()