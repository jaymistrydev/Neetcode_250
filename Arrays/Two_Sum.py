from typing import Any


class Solution:
    def twoSumBruteForce(self, nums: list[int], target: int) -> list[int]:
        for i in range(len(nums)):
            for j in range(i+1,len(nums)):
                if nums[i]+nums[j]==target:
                    return [i,j]
        return []

#Time Complexity: O(n^2) due to nested loops
#Space Complexity: O(1)

    def twoSumOptimized(self, nums: list[int], target: int) -> list[int]:
        num_to_index: dict[int, int] = {}
        for i,num in enumerate(nums):
            complement=target-num
            if complement in num_to_index:
                return [num_to_index[complement], i]
            num_to_index[num] = i
        return []

#Time Complexity: O(n) due to single pass through the list
#Space Complexity: O(n) due to the hash map

    def twoSumTwoPointer(self, nums: list[int], target: int) -> list[int]:
        nums_with_index = [(num, i) for i, num in enumerate(nums)]
        nums_with_index.sort()
        left, right = 0, len(nums) - 1
        while left < right:
            current_sum = nums_with_index[left][0] + nums_with_index[right][0]
            if current_sum == target:
                return [nums_with_index[left][1], nums_with_index[right][1]]
            elif current_sum < target:
                left += 1
            else:
                right -= 1
        return []

#Time Complexity: O(n log n) due to sorting
#Space Complexity: O(n) due to storing indices

def main() -> None:
    input_data = ([2, 7, 11, 15], 9)  # Replace with test input.
    solution = Solution()
    result = solution.twoSumBruteForce(input_data[0], input_data[1])
    print(result)

    result = solution.twoSumOptimized(input_data[0], input_data[1])
    print(result)

    result = solution.twoSumTwoPointer(input_data[0], input_data[1])
    print(result)

    # Expected output: [0, 1] for both methods


if __name__ == "__main__":
    main()
