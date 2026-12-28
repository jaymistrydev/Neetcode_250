class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        seen = set()
        for num in nums:
            if num in seen:
                return True
            seen.add(num)
        return False

    def containsDuplicateBruteForce(self, nums: list[int]) -> bool:
        for i in range(len(nums)):
            for j in range(i + 1, len(nums)):
                if nums[i] == nums[j]:
                    return True
        return False


def main() -> None:
    input_data = list(map(int, input().split()))
    solution = Solution()
    
    result_brute_force = solution.containsDuplicateBruteForce(input_data)
    print(result_brute_force)

    result = solution.containsDuplicate(input_data)
    print(result)


if __name__ == "__main__":
    main()
