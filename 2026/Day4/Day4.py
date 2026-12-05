class Day4:
    def __init__(self, file_name:str) -> None:
        with open(file_name, 'r') as input_file:
            self.barcodes = [l.strip('\n') for l in input_file.readlines()]
                    
    def part1(self) -> int:
        total_instructions: int = 0
        for barcode in self.barcodes:
            for prefix_length in range(1, len(barcode)+1):
                prefix = [c for c in barcode[0:prefix_length]]
                for code_index in range(len(barcode)):
                    if prefix[code_index % prefix_length] == '?': 
                        if barcode[code_index] != '?':
                            prefix[code_index % prefix_length] = barcode[code_index]
                    else:
                        if barcode[code_index] != '?' and prefix[code_index % prefix_length] != barcode[code_index]:
                            break
                else:
                    total_instructions += prefix_length
                    break

        return total_instructions
        
    
    def part2(self) -> int:
        self.barcodes = [''.join(self.barcodes)]
        return self.part1()