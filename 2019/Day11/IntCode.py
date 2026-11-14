from collections import deque
from Robot import Robot

class IntCode:
    def __init__(self, program: str):
        with open(program, 'r') as input_file:
            ints: list[int] = [int(i) for i in input_file.read().split(',')] 
        
        self._memory: dict[int] = {e[0]: e[1] for e in enumerate(ints)}
        self._opcode_parameters = {1: 3, 2: 3, 3: 1, 4: 1, 5: 2, 6: 2, 7: 3, 8: 3, 9: 1, 99: 0}
        self._relative_base = 0
        self._inputs: deque[int] = deque()
        self._outputs: list[int] = list()
        self._robot = Robot()

    def set_input(self, input_value: int) -> None:
        self._inputs.append(input_value)
        
    def get_input(self) -> int:
        return self._inputs.popleft()

    def get_paramter(self, mode: int, address: int) -> int:
        if mode == 0:
            return self.read_memory(self.read_memory(address))
        elif mode == 1:
            return self.read_memory(address)  
        else:
            return self.read_memory(self.read_memory(address)+self._relative_base)

    def execute(self,start_colour) -> (int, str):
        ip: int = 0
        self._robot.start_colour = start_colour
        self._inputs.append(start_colour)
        while True:
            opcode: int = self._memory[ip] % 100
            param_modes: str = str(self._memory[ip] // 100)[::-1]
            num_params: int = self._opcode_parameters[opcode]
            params: dict[int:int] = dict()
            for i in range(1,num_params+1):
                params[i] = int(param_modes[i-1]) if i <= len(param_modes) else 0
            
            if opcode == 1:
                value: int = self.get_paramter(params[1],ip+1) + self.get_paramter(params[2],ip+2)
                self.write_memory(params[3],ip+3,value)
                ip += (num_params + 1)
            elif opcode  == 2:        
                value: int = self.get_paramter(params[1],ip+1) * self.get_paramter(params[2],ip+2)
                self.write_memory(params[3],ip+3,value)
                ip += (num_params + 1)
            elif opcode == 3:
                value: int = self.get_input()
                self.write_memory(params[1],ip+1,value)
                ip += (num_params + 1)
            elif opcode == 4:
                self._outputs.append(self.get_paramter(params[1],ip+1))
                if len(self._outputs) == 2:
                    # move robot
                    next_input: int = self._robot.move_and_paint(self._outputs[0],self._outputs[1])
                    
                    # set next input to colour of grid square robot is on
                    self.set_input(next_input)
                    
                    # clear outputs
                    self._outputs.clear()
                    
                ip += (num_params + 1)
            elif opcode == 5:
                # jump if true
                if self.get_paramter(params[1],ip+1) != 0:
                    ip = self.get_paramter(params[2],ip+2)
                else:
                    ip += (num_params + 1)
            elif opcode == 6:
                if self.get_paramter(params[1],ip+1) == 0:
                    ip = self.get_paramter(params[2],ip+2)
                else:
                    ip += (num_params + 1)
            elif opcode == 7:
                value: int = 1 if self.get_paramter(params[1],ip+1) < self.get_paramter(params[2],ip+2) else 0
                self.write_memory(params[3],ip+3,value)
                ip += (num_params + 1)
            elif opcode == 8:
                value: int = 1 if self.get_paramter(params[1],ip+1) == self.get_paramter(params[2],ip+2) else 0
                self.write_memory(params[3],ip+3,value)
                ip += (num_params + 1)
            elif opcode == 9:
                self._relative_base += self.get_paramter(params[1],ip+1)
                ip += (num_params + 1)
            elif opcode == 99:
                return (self._robot.painted, self._robot.draw_grid())
            else:
                raise Exception("Invalid instruction")
        
    def write_memory(self, param: int, offset: int, value: int) -> None:
        position = self.read_memory(offset)
        if param == 2:
            position += self._relative_base
        self._memory[position] = value
        
    def read_memory(self, position: int) -> int:
        try:
            return self._memory[position]
        except KeyError:
            self._memory[position] = 0
            return self._memory[position]