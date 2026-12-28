class Solution:
    def solve(self, nums: list[int]) -> bool:
        seen = set()
        for num in nums:
            if num in seen:
                return True
            seen.add(num)
        return False


def main() -> None:
    input_data = list(map(int, input().split()))
    solution = Solution()
    result = solution.solve(input_data)
    print(result)


if __name__ == "__main__":
    main()
