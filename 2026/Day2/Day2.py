class Day2:
    def __init__(self, file_name:str) -> None:
        self.waypoint_indexes: dict[str, int] = {w: i for i, w in enumerate('roygbv')}
        with open(file_name, 'r') as input_file:
            self.program: str = input_file.readline() 
            
    def distance_between(self, start_waypoint: str, end_waypoint: str) -> int:
        distance: int = self.waypoint_indexes[end_waypoint] - self.waypoint_indexes[start_waypoint]
        if distance <= 0:
            distance = 6 + distance
        return distance
            
    def part1(self) -> int:
        distance: int = 0
        curr_waypoint: str = 'r'        # starts at red
        for next_waypoint in self.program:
            distance += self.distance_between(curr_waypoint, next_waypoint)
            curr_waypoint = next_waypoint
        return distance
    
    def part2(self) -> int:
        # rearrange program to get max distance
        self.program = ''.join([w * self.program.count(w) for w in 'rvbgyo' if w in self.program])
        
        # run arranged program to get distance (Part 1)
        return self.part1()