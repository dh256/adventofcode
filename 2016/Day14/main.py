import hashlib
import re

def calculate_stretch_hash(salt: str, index: int) -> str:
    next_val: str = f'{salt}{index}'
    for _ in range(0,2017):
        next_val = hashlib.md5(next_val.encode()).hexdigest()
    return next_val

def solution(salt: str, part: int) -> int:
    hash_digests: dict[int, str] = {}       # cache of hash digests {salt+index}
    keys_found: int = 0                     
    regex_three_chars: str = '(.)\\1{2}'
    index: int = 0
    while True: 
        # get next hash_digest from hash_digests
        if index not in hash_digests.keys():
            hash_digests[index] = calculate_stretch_hash(salt, index) if part == 2 else hashlib.md5(f'{salt}{index}'.encode()).hexdigest()
        hash_digest = hash_digests[index]
        
        # check if hash_digest a possible candidate (3 repeating chars)
        # if so, search next 1000 hash_digests for 5 repeating chars
        # if one found, increment keys_found by 1 and stop looking. 
        # if keys_found is 64 return current index as answer 
        is_candidate: re.Match[str] | None = re.search(regex_three_chars,hash_digest)
        if is_candidate:
            char: str = hash_digest[is_candidate.span(0)[0]]
            regex_five_chars: str = f'({char})\\1{{4}}'
            for i in range(index+1,index+1001):
                if i not in hash_digests.keys():
                    hash_digests[i] = calculate_stretch_hash(salt, i) if part == 2 else hashlib.md5(f'{salt}{i}'.encode()).hexdigest()
                hash_digest = hash_digests[i]
                
                if re.search(regex_five_chars,hash_digest):
                    keys_found += 1
                    if keys_found == 64:
                        return index
                    else:
                        break
          
        index += 1

        
def main():
    salt: str = "ngcjuoqr"
    print(f'Part 1: {solution(salt,1)}')
    print(f'Part 2: {solution(salt,2)}')

if __name__ == "__main__":
    main()
