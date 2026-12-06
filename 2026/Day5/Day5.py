from itertools import product
import re
from collections import deque
from dataclasses import dataclass, field
from enum import Enum, auto


class ButtonOp(Enum):
    DIVIDE=1
    MULTIPLY=2
    BKSPC=3
    CONCAT=4
    REPLACE=5
    OCT=6
    

@dataclass
class Button:
    description: str = field(init=True)
    op: ButtonOp = field(kw_only=True,init=False)
    a: str = field(kw_only=True,init=False)
    b: str = field(kw_only=True,init=False)

    def __post_init__(self):
        regex = re.compile(r'\d+')
        if 'bksp' in self.description:
           self.op = ButtonOp.BKSPC
        elif 'oct' in self.description:
            self.op = ButtonOp.OCT
        else:
            args = regex.findall(self.description)
            self.a = args[0]
            if '*' in self.description:
                self.op = ButtonOp.MULTIPLY
            elif '/' in self.description:
                self.op = ButtonOp.DIVIDE
            elif '->' in self.description:
                self.op = ButtonOp.REPLACE
                self.b = args[1]
            else:
                self.op = ButtonOp.CONCAT 
            
    def process(self, display: str,part: int=1) -> str:
        if self.op == ButtonOp.CONCAT:
            if display == '0':
                new_display = self.a
            else:
                new_display = display + self.a
        elif self.op == ButtonOp.MULTIPLY:
            new_display = f'{int(display) * int(self.a)}'
        elif self.op == ButtonOp.DIVIDE:
            new_display = f'{int(display) // int(self.a)}'
        elif self.op == ButtonOp.REPLACE:
            new_display = display.replace(self.a, self.b)
        elif self.op == ButtonOp.OCT:
            new_display = oct(int(display))[2:]
        elif self.op == ButtonOp.BKSPC:
            if len(display) == 1:
                new_display = '0'
            else:
                new_display = display[:-1]
        
        # for part 2 do not return new_display if length is > 4
        if part == 2 and len(new_display) > 4:
            return display
        else:
            return new_display
            
            
class Day5:
    def __init__(self, file_name:str) -> None:
        with open(file_name, 'r') as input_file:
            self.buttons: dict[int, Button] = {i: Button(description=b) for i, b in enumerate(input_file.readline().strip('\n').split())}
    
    def valid_buttons(self, display:str) -> list[int]:
        '''
        Required For Part 2
        '''
        valid: list[int] = list()
        for i, button in self.buttons.items():
            if button.op == ButtonOp.CONCAT:
                if len(display) < 4:
                    valid.append(i)
            elif button.op == ButtonOp.MULTIPLY:
                if display != '0' and (int(display) <= (9999 // int(button.a))):
                    valid.append(i)
            elif button.op == ButtonOp.DIVIDE:
                if display != '0':                
                    valid.append(i)
            elif button.op == ButtonOp.OCT:
                if display != '0' and (int(display) <= 4095):
                    valid.append(i)
            elif button.op == ButtonOp.BKSPC:
                if display != '0':                
                    valid.append(i)
            elif button.op == ButtonOp.REPLACE:
                if display.count(button.a) > 0:
                    valid.append(i)
        return valid
                
                
    def part1(self) -> int:
        '''
        Work all combinations of 1, 2 and 3 button presses and apply
        Keep all numbers reached in a set and sum up to get answer
        '''
        numbers_reached: set[str] = set()
        for i in range(1,4):
            for buttons in product(self.buttons.values(), repeat=i):
                display: str = '0'
                for button in buttons:
                    display = button.process(display)  
                numbers_reached.add(display)

        return sum(map(lambda s: int(s), numbers_reached))
    
    
    def part2(self) -> int:
        '''
        Trick is to realise that only certain button presses are valid:
            Oct can work on any display between 1 and 4095 (4096 and above all have five digits)
            [/a] can work on any number except 0
            [*a] can work on any number between 1 and 9999 // a
            [a->b] can work on any number containing a
            [a] can work on any number with a length of 3 or less
            [bkspc] can work on any number except 0

        Start with 0:
            Valid button presses are:
                [a] 
                [a->b] if a == 0
            Push these buttons onto a Q (with display value). 
        
        Take each button in turn and apply button press to get new display value. 
        Then for new display value work out valid moves, push each of these onto Q (unless already displayed, keep these in a set)
        Keep going until Q empty
        Sum together all numbers in displayed set - answer
        '''
        
        numbers_visited: set[str] = set()
        q: deque[tuple[str, list[int]]] = deque([('0',self.valid_buttons('0'))])
        while len(q) > 0:
            display, valid_buttons = q.popleft()
            numbers_visited.add(display)
            for button_index in valid_buttons:
                new_display = self.buttons[button_index].process(display,2)
                if new_display not in numbers_visited:
                    q.append((new_display,self.valid_buttons(new_display)))
            
                    
        return sum(map(lambda s: int(s), numbers_visited))