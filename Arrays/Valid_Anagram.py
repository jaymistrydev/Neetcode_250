from typing import Any


class Solution:
    def solveBruteForce1(self, s: str, t: str) -> bool:
        if len(s)!=len(t):
            return False
        return sorted(s) == sorted(t)

#Time Complexity: O(nlogn) due to sorting
#Space Complexity: O(1)

    def solveBruteForce2(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        count_s: dict[str, int] = {}
        count_t: dict[str, int] = {}
        for char in s:
            count_s[char]=count_s.get(char,0)+1
        for char in t:
            count_t[char]=count_t.get(char,0)+1 
        return count_s == count_t
        
#Time Complexity: O(n+m) due to counting characters
#Space Complexity: O(n) due to storing character counts


def main() -> None:
    s = "rat"  
    t = "car"  
    solution = Solution()
    result = solution.solveBruteForce1(s, t)
    print(result)

    result = solution.solveBruteForce2(s, t)
    print(result)



if __name__ == "__main__":
    main()
