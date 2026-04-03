import pytest
from day18 import solution

part1_data: list[tuple[str,int,int]] = [('tests/test1.txt',3,6),('tests/test2.txt',10,38)]

@pytest.mark.parametrize("file_name,rows,result",part1_data)
def test_solution(file_name:str, rows: int, result: int):
    assert(solution(file_name,rows) == result)
