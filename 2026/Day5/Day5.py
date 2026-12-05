from itertools import product
import re

class Day5:
    def __init__(self, file_name:str) -> None:
        with open(file_name, 'r') as input_file:
            self.buttons = input_file.readline().strip('\n').split()

    def process_button(self, button:str, display: str) -> str:
        regex = re.compile(r'\d+')
        if 'oct' in button:
           # convert display to base 8
           new_display = oct(int(display))[2:]
        elif 'bksp' in button:
            if len(display) == 1:
                new_display = '0'
            else:
                new_display = display[:-1]
        elif '*' in button:
            a = regex.findall(button)[0]
            new_display = f'{int(display) * int(a)}'
        elif '/' in button:
            a = regex.findall(button)[0]
            new_display = f'{int(display) // int(a)}'
        elif '->' in button:
            a, b = regex.findall(button)
            new_display = display.replace(a, b)
        else: 
            a = regex.findall(button)[0]
            if display == '0':
                new_display = a
            else:
                new_display = display + a     

        '''
        if len(new_display) <= 4:
            return new_display
        else:
            return display
        '''
        return new_display
            
                
    def part1(self) -> int:
        numbers_reached: set[str] = set()
        for i in range(1,4):
            for buttons in product(self.buttons, repeat=i):
                display: str = '0'
                for button in buttons:
                    display = self.process_button(button, display)    
                numbers_reached.add(display)

        return sum(map(lambda s: int(s), numbers_reached))
    
    def part2(self) -> int:
        pass