class Day1:
    def __init__(self, file_name:str) -> None:
        with open(file_name, 'r') as input_file:
            item_codes: list[int] = list(map(lambda s: int(s.strip('\n')),input_file.readlines()))
            
        item_counts: dict[int, int] = dict()
        for item_code in item_codes:
            try:
                item_counts[item_code] += 1
            except KeyError:
                item_counts[item_code] = 1
                
        self.ordered_item_counts: list[tuple[int,int]] = sorted(item_counts.items(),key=lambda i: i[1], reverse=True)
        
    def item_totals(self, start:int, end: int|None) -> int:
        item_total: int = 1
        for item_count in self.ordered_item_counts[start:end]:
            item_total *= item_count[0]
        return item_total
    